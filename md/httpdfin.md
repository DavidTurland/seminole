# <classname>HttpdFileInfo</classname> Reference

## Introduction



Generally, a distinction is made between a file's contents and
metadata concerning the file. HttpdFile
objects provide access to a file's contents, while
HttpdFileInfo objects provide access to file
metadata. HttpdFileInfo instances are
generally created by the caller and populated by .

## Public Methods

### <function>IsDir</function>



bool
HttpdFileInfo::IsDir



Determine whether this HttpdFileInfo object
refers to a directory, on platforms where this concept exists.



Returns true if a directory,
false if not.

### <function>FileSystem</function> (getter)



HttpdFileSystem \*HttpdFileInfo::FileSystem



Returns the file system provider associated with this file.

### <function>MimeType</function> (getter)



const char
\*HttpdFileInfo::MimeType



Determine the MIME type of the file described
by the parent HttpdFileInfo object.



Returns a pointer to a string containing the
MIME type encoding upon success, or
`NULL` upon failure.




This method should not be considered an absolute guarantee of
file type; some platforms do not provide any method for
explicitly describing a file's contents other than direct
inspection, so on such systems this method provides at best an
educated guess based on naming conventions, etc.

### <function>Size</function> (getter)



unsigned long
HttpdFileInfo::Size



Determine the size in octets of the file described
by the parent HttpdFileInfo object.



Returns the number of octets (on systems with 8-bit bytes, this
also happens to be the number of bytes).

### <function>FileSystem</function> (setter)



void
HttpdFileInfo::FileSystem
HttpdFileSystem \*p\_fs



This method is used to set the associated provider of the file.

### <function>LastModificationTime</function> (setter)



void
HttpdFileInfo::LastModificationTime
const struct tm \*p\_tm



This method is used to set the last modification time of the file
information. Normally it is only used by providers of a
interface.

### <function>CreationTime</function> (setter)



void
HttpdFileInfo::CreationTime
const struct tm \*p\_tm



This method is used to set the creation time of the file
information. Normally it is only used by providers of a
interface.

### <function>Size</function> (setter)



void
HttpdFileInfo::Size
unsigned long sz



This method is used to set the size (in bytes) of the file
information. Normally it is only used by providers of a
interface.

### <function>IsDir</function> (setter)



void
HttpdFileInfo::IsDir
bool is\_it



This method is used to set the directory flag of the file
information. Normally it is only used by providers of a
interface.

### <function>MimeType</function> (setter)



void
HttpdFileInfo::MimeType
const char \*p\_type
bool must\_free



This method is used to set the MIME type of the file
information. If must\_free is true, it is assumed
that the storage for p\_type was allocated
with .
Normally it is only used by providers of a interface.

### <function>Location</function> (getter)



HttpdParameter
HttpdFileInfo::Location



This obtains the location property of the file. This is an internal
value that should be used by a provider
to track the referenced file.



The purpose of the location is to split apart the operation of finding
a file from a catalog and to actually doing I/O from the file. Of course,
for some operating systems (such as POSIX) this can
store the file name if separating these two actions is impossible.



Because this data is specific to a provider only
the associated provider should be used to open the file.

### <function>Location</function> (setter)



void
HttpdFileInfo::Location
HttpdParameter  param
bool must\_free



This method is used to set the location tag of the file
information. If must\_free is true, it is assumed
that the storage for `mpVoid` field of
param was allocated
with .
Normally it is only used by providers of a interface.

## Public Data



HttpdFileInfo contains no publically
accessible data members.