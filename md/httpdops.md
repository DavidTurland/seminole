# <classname>HttpdOpSys</classname> Reference

## Introduction



HttpdOpSys serves as an abstraction layer
between Seminole's platform-independent code and the specific
interfaces offered by the host operating system. Primarily, it
provides generic memory and process management facilities, since
these are the most basic requirements for Seminole.



More detailed architectural discussion of Seminole's portability
mechanisms can be found in .



When requesting services from the underlying host operating system
through HttpdOpSys, it is possible for
internal errors to eventually be returned to the caller within
Seminole. However, these errors are abstracted to generic
equivalents which are descriptive of the error condition, but do
not depend on any platform-specific representation. The possible
OS errors are listed in .

**OS Abstraction Layer Error Codes**

| Constant | Meaning |
| --- | --- |
| ERR\_NOTFOUND | File, directory, or entity not found |
| ERR\_SYSPERM | Administrative permission denied |
| ERR\_NOTREADY | Device, resource, or unit not ready |
| ERR\_LIMITRCHD | Maximum limit or capacity reached |
| ERR\_IO | Low-level or hardware I/O error |
| ERR\_WRONGTYPE | Inappropriate type or target for operation |
| ERR\_OUTOFMEM | Ran out of memory |
| ERR\_BADPARAM | Invalid or out-of-range parameter |
| ERR\_BADFORMAT | The provided data is corrupted or not in a valid format. |
| ERR\_UNKNOWN | Unknown/untranslatable error |

## Public Methods

### <function>Malloc</function>



void
\*HttpdOpSys::Malloc
size\_t sz



Allocate new memory sz bytes
in length.



Returns a pointer to a buffer of at least the requested size,
taking into account host alignment requirements, or
`NULL` upon error.

### <function>Free</function>



void
HttpdOpSys::Free
void \*p\_ptr



Release a block of allocated memory pointed to by p\_ptr.

### <function>Realloc</function>



void
\*HttpdOpSys::Realloc
void \*p\_oldptr
size\_t newsz



Expand or shrink the size of the memory block pointed to by p\_oldptr, to be newsz bytes in length.



Returns a revised pointer upon success, or `NULL`
upon failure.




If Realloc() fails to change the size of a
given block of memory, the original block is invalidated and
cannot be used.

### <function>Fork</function>



bool
HttpdOpSys::Fork
void (\*p\_func)(HttpdParameter p1, HttpdParameter p2,
HttpdParameter p3)
HttpdParameter p1
HttpdParameter p2
HttpdParameter p3



Create a new process, job, or task (depending on the host
platform), which will immediately enter the function p\_func, passing it p1, p2, and p3 as arguments.



Returns true upon successful process
creation, false upon failure.

### <function>JoinAll</function>



void
HttpdOpSys::JoinAll



This method is called after Httpd ceases to
Fork() new threads, in order to wait for
existing threads to die. This is done to ensure internal
consistency of the handler chain.



When JoinAll() returns, all subthreads have
completed their processing and exited.

### <function>NativeFileSystem</function>



HttpdFileSystem \*
HttpdOpSys::NativeFileSystem



Some operating systems have their own native file systems (well, most
actually). On these systems, the native filesystem is abstracted
as a interface
(HttpdFileSystem).



On operating systems that do not have a native file system available
this routine shall return `NULL`.

### <function>OpenSystemFile</function>



int
HttpdOpSys::OpenSystemFile
const char \*p\_filename
HttpdDataSource \*&p\_source



This routine maps a native operating system file to a
abstraction.



The address of the created data source object is placed in
p\_source. When the object is no longer
needed it should be released with .



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ).




This routine is optional and does not have to be implemented.
If implemented, the symbol HTTPD\_HAVE\_NATIVE\_FILE\_SOURCES
should be defined.

### <function>CloseSystemFile</function>



void
HttpdOpSys::CloseSystemFile
HttpdDataSource \*p\_source



This releases the file mapping created with
. The data source pointed to by
p\_source is no longer valid after this
method is called.

## Public Data



HttpdOpSys contains no publically
accessible data members.