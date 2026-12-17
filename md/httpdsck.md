# <classname>HttpdSocket</classname> Reference

## Introduction



HttpdSocket serves as a container for
platform-specific network operations, and provides abstract access
to a communication endpoint connected with a client.



HttpdSocket is derived from
HttpdWritable and provides an implementation for
its abstract interface.



The current implementation of HttpdSocket
closely mirrors the Berkeley sockets API, and
hence will be quite familiar to experienced UNIX or WinSock programmers. It is
expected that additional abstraction or separation of platform
independent and dependent code will occur in this area, so its
interfaces are subject to future change.



The HttpdSocket is derived from
and thus provides an interface for
writing data.



Generally, HttpdSocket itself is
encapsulated by an HttpdRequest object, so
it is often of little concern to programmers modifying Seminole
within the existing framework (e.g. adding a handler).

## Public Methods

### <function>Write</function>



int
HttpdSocket::Write
size\_t nbytes
const void \*ptr



Given a pointer ptr to a
block of storage nbytes bytes in
length, attempt to write the data therein to a network endpoint
(socket).



It is important to note that some network APIs
have semantics which make it possible for writes to return
successfully, yet incomplete, as opposed to blocking until an
error occurs or all data has been written.
Write takes the latter approach, so Seminole
programmers need not make allowances for it.



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ).

### <function>ReadN</function>



ssize\_t
HttpdSocket::ReadN
void \*ptr
size\_t nbytes



Given a pointer ptr to a
block of previously allocated storage, read
nbytes bytes of data from a
network endpoint (socket).



It is important to note that some network APIs
have semantics which make it possible for reads to return
successfully, yet incomplete, as opposed to blocking until an
error occurs or all data has been read.
WriteN takes the latter approach, so Seminole
programmers need not make allowances for it.



Returns the total number of bytes read upon success, or a
platform-dependent negative value upon error.

### <function>Gets</function>



bool
HttpdSocket::Gets
char \*p\_buf
size\_t maxbuf
unsigned int timeout



Given a pointer p\_buf to a
block of previously allocated storage, read one line from the
communications endpoint represented by the parent
HttpdSocket object, assuming that each line
is terminated by a newline character (ASCII
line feed). The value of maxbuf
is used to advise Gets() of the maximum length
of the storage pointed to by p\_buf. The resulting string is
terminated by an ASCII `NUL`
character.



It is worth noting that a carriage return may be embedded in the
buffer, as Gets() does not purge them.



If an entire input line is not received in
timeout seconds this function
should return false.



Returns true on success,
false upon failure.

### <function>Socket</function>



bool
HttpdSocket::Socket



Initializes a communications endpoint, which can subsequently be used
to receive a connection from clients, or to establish an outbound
connection with a server.



Calling Socket() is a generally a
prerequisite for calling any other method in
HttpdSocket meaningfully.



Returns true on success,
false upon failure.

### <function>Close</function>



void
HttpdSocket::Close



Destroys the communications endpoint associated with the parent
HttpdSocket object.
Close() does not perform an orderly cleanup
of an active connection, so if graceful
termination of a connection is desired, use the
Shutdown() method instead.

### <function>Listen</function>



bool
HttpdSocket::Listen
unsigned short port



Causes a previously initialized communications endpoint to be
placed into a listening state, so that network clients can connect
to it. The local port designated by port is used to discriminate incoming
connections.



Returns true on success,
false upon failure.

### <function>Connect</function>



bool
HttpdSocket::Connect
HttpdIpAddress addr
unsigned short port



Causes a previously initialized communications endpoint to be
connected with a remote system and process. The remote system's
network address is provided in addr, while the remote port is provided
in port.



Returns true on success,
false upon failure.

### <function>Shutdown</function>



void
HttpdSocket::Shutdown



Destroys the communications endpoint associated with the parent
HttpdSocket object. The currently
established connection, if any, is first closed in an orderly
fashion.

### <function>Accept</function>



bool
HttpdSocket::Accept
HttpdParameter &con
HttpdIpAddress &client\_addr



Accept incoming connections to the communications endpoint
(previously prepared with Listen())
contained within the parent HttpdSocket
object.



Upon successful acceptance of a new connection, the peer's network
address is placed in client\_addr, while a handle for the
connection itself is placed in con. Once the new connection is
appropriately dispatched (typically by the creation of a new
server thread, process, or task), Accept() can be
called again to set up the next incoming connection request on the
original endpoint. Thus, each connection accepted creates a new,
unique pair of endpoints.



Returns true on success,
false upon failure.




If necessary, a newly accepted connection should be aborted by means
of the method.

### <function>Cancel</function>



static void
HttpdSocket::Cancel
HttpdParameter param



After acceptance of a new connection via
, it is possible to find that
the connection should be prematurely ended, either for
administrative reasons or system errors. In that case, the new
connection should be aborted by means of this method.