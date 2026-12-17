# <classname>HttpdDirectory</classname> Reference

## Introduction



For those filesystems which support the concept of hierarchical
namespaces or file listings,
HttpdDirectory objects provide the ability
to traverse one directory's contents in a linear fashion.

## Public Methods

### <function>Name</function>



const char
\*HttpdDirectory::Name



Return the currently loaded directory entry in this
HttpdDirectory object. The syntax
of the resultant string is entirely system-dependent.



The provided string pointer is valid until the originating
HttpdDirectory is closed.

### <function>Next</function>



bool
HttpdDirectory::Next



Load the next directory entry in series within the parent
HttpdDirectory object.



Returns true if successful,
false if no further directory entries
exist.

### <function>Close</function>



void
HttpdDirectory::Close



Destroy the HttpdDirectory object and release
any allocated resources. After calling this method the pointer to
the HttpdDirectory is no longer valid.

## Public Data



HttpdDirectory contains no publically
accessible data members.