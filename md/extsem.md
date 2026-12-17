# Extending Seminole

## Introduction



For programmers used to the functionality offered by
HTTP servers such as
Apache, Seminole's sparse feature-set
and intimate API may seem like liabilities.
Embedded systems programmers, on the other hand, will recognize
those attributes as its greatest strengths. However, since it is
neither possible nor desireable to predict every application which
will incorporate Seminole, extending Seminole's functionality is a
natural requirement in most cases. This chapter attempts to answer
basic questions implementors are expected to raise, and provide a
starting point to begin making changes in a logical way.



As discussed in the introductory sections of this manual,
Seminole's design is quite modular. Great care was taken to
abstract mundane protocol issues and hide irrelevant complexity
within a set of clean interfaces. For these reasons, the
difficulty of adding code to Seminole ranges from trivial
(adding handlers or tweaking isolated routines) to slightly
involved (porting the environmental abstraction layers to a
radically different system, or heavily altering a core class).

## Adding Handlers

### Basics



By far the easiest way to extend Seminole is by adding new
handlers. In many cases, the combination of a few custom handlers
with the utility classes provided out of the box are sufficient to
successfully integrate Seminole into your application or system.



As discussed briefly in the first chapter, Seminole services
incoming requests by calling each registered handler until one
willing to service the request is found, or all handlers have
declined. When handlers are instantiated during Seminole's
initialization, one of the constructor arguments represents a
URL-space prefix used to discriminate requests
for which that handler is responsible. The handler chain
maintained by Seminole is sorted in decreasing prefix order, such
that the longest match for any given request will always be taken.



Two handlers are provided with Seminole because of their common
necessity; the HttpdRedirector class
provides for HTTP redirections, and the
HttpdFileHandler class implements a
POSIX filesystem reader suitable for providing
file service through Seminole. Both classes are fully documented
in the preceding chapters.



All Seminole handlers are derived from the abstract
HttpdHandler class, which provides
appropriate linkages for the handler chain as well as any common
handler methods. Classes derived from
HttpdHandler must provide their own version
of the virtual method Handle(),
which serves as the primary entry point and request dispatch
routine for a handler. Needless to say, in threaded environments,
multiple instances of a given handler may be processing requests
simultaneously.

### Conventions



Most conceivable types of handlers will need to follow certain
conventions. Since they must be registered with a certain
URL prefix, and the checking of each request's
URL takes place within every handler (until a
handler dispatches the request), it is necessary for each installed
handler instance to know its own prefix. The prefix is given as a
constructor argument when the handler object is instantiated, and
subsequently used to populate the member
mpPrefix (inherited from
HttpdHandler). Care should be taken in
deciding how to do this; if the implementor can be certain that the
pointer passed into the constructor will remain valid throughout
the handler's lifetime, then a simple assignment will suffice.
Otherwise, a call to StrVCat() (or anything else
allocating dynamic storage) may be appropriate, as shown in ).



mpPrefix is used by
the IsMe() method (also inherited from
HttpdHandler) to determine whether a request
is appropriate for the calling handler. Typically the first thing
done in each handler's Handle() is a call to
IsMe(), passing a pointer to the current
request being examined by Handle(); if the
return value is `NULL`, then there is no further
work to be done, and Handle() returns
false, indicating that Seminole should
continue to traverse the handler chain looking for a better
candidate. Otherwise, IsMe() returns the
request path with the prefix portion removed (so in the case of a
handler registered to service
`/abc/def`, the handler-specific
portion of `/abc/def/ghi` would be
`/ghi`). Note that there are
certain scenarios where the longest match according to
IsMe() is not, in fact, the most desireable.
For example, given the URL
`/productlogo.jpg`, with handlers
installed on the prefixes `/` and
`/product`, requests for
`/productlogo.jpg` would actually
be accepted by the handler registered on
`/product`, which in this case is
unlikely to be the intended behavior. For these situations, the
IsMyPath() method is provided in
HttpdHandler. The calling conventions are
the same, except that IsMyPath() takes a
second argument, a const char specifying the path
delimiter (which is usually /, but the option is
left to the implementor). IsMyPath() is
somewhat more discriminating; it checks the request path and
ensures that prefix actually maps to one segment in a hierarchical
URL rather than merely a matching substring of a
path belonging to another handler. Thus, in the previous example,
since `/productlogo.jpg` does not
contain `/product` as a path
segment (as a URL like
`/product/info.html` would), that
handler would receive a `NULL` return value from
IsMyPath() and allow the succeeding handlers
to pick up the request. The typical scenario in which this problem
might be encountered is serving files from a hierarchical
filesystem, but many other possibilities exist. Both interfaces
are provided for flexibility, and they are almost equivalent in
terms of processing cost.



Once the question of acceptance or rejection is settled, the
handler is responsible for processing the request in its entirety;
after Handle() returns, the client network
connection is shut down with no further work done.



### A Skeletal Handler



```
class NewHandler : public HttpdHandler
{
  // some public data members
public:
  NewHandler(const char *p_prefix);
  virtual ~NewHandler();

  virtual bool Handle(HttpdRequest *p_request);
  // some public functions
};

// ...

NewHandler::NewHandler(const char *p_prefix)
{
  mpPrefix = HttpdUtilities::StrVCat(p_prefix, (char *)0);
}

NewHandler::~NewHandler()
{
  HttpdOpSys::Free((char *)mpPrefix);
}

// ...

bool NewHandler::Handle(HttpdRequest *p_request)
{
  const char *p_req_path = IsMe(p_request);

  // or perhaps this instead, if we're worried about the IsMe()
  // ambiguities mentioned above:
  //
  // const char *p_req_path = IsMyPath(p_request, '/');

  if (p_req_path != NULL)
  {
    // this request is a match.

    // perform some processing...

    return(true);
  }
  else
   return (false); // this request doesn't match our prefix.
}
```

### <acronym>CGI</acronym> Processing



Most non-trivial handlers needing to accept input from a dynamic
source will need to use the Common Gateway Interface,
CGI. By making use of the provided
HttpdCgiParameter class, handler
implementors can quickly take care of retrieving
CGI input and concentrate on their real work.



CGI permits an arbitrary number of name/value
pairs to be passed to an HTTP server, either as
part of the URI (known as
URL-encoded parameters) or as request data via
the `POST` method. handles `POST` data, and expects a pointer to the
current HttpdRequest. parses parameters encoded in a
URI string, and expects a string pointer to
same. In either case, the parsing method returns a pointer to a
HttpdCgiParameter object representing the
start of a chain. This chain is a singly linked list with each
node containing the name and value (specifically, an
HttpdPair member called mPair) of
each parameter found. The mpNext member serves
as a pointer to the next HttpdCgiParameter,
or `NULL` if the end of the chain has been reached.



shows a chunk of code that might be
found in a custom handler. In this simple example, we can accept
up to three URL-encoded arguments, named
foo, bar, and
baz. Each of these in turn is used to set
integer variables in the handler, and presumably to control
behavior somewhere else. If the arguments were to be passed via
the HTTP `POST` method,
one need only call instead with a
pointer to the HttpdRequest being handled.
In all other respects the example would be the same.




### Parsing <acronym>CGI</acronym> Parameters



```
// ...

int foo = 0;
int bar = 0;
int baz = 0;
HttpdCgiParameter *paramhead, *paramcur;

// ...

// Retrieve all the CGI parameters that were encoded in our URI,
// previously saved into *p_uri by Handle().

paramhead = paramcur = HttpdCgiParameter::ParseUriString(p_uri);

if (paramhead != NULL)
{

  // If we're here, then we must have gotten something.  Iterate
  // through the parameter list.

  while (paramcur != NULL)
  {

    // We only care about foo, bar, and baz.  Other parameters
    // are ignored (a real handler might throw a syntax/usage
    // error instead).

    if (strcmp("foo", paramcur->mPair.mpKey) == 0)
    {
      foo = atoi(paramcur->mPair.mpValue);
    }

    if (strcmp("bar", paramcur->mPair.mpKey) == 0)
    {
      bar = atoi(paramcur->mPair.mpValue);
    }

    if (strcmp("baz", paramcur->mPair.mpKey) == 0)
    {
      baz = atoi(paramcur->mPair.mpValue);
    }

    // Follow the forward link to the next parameter.
    paramcur = paramcur->mpNext;
  }

  // All done, so free the parameter list.
  // It's important that the *head* of the list be freed, obviously.

  HttpdCgiParameter::FreeList(paramhead);

}

// ...
```