# <classname>HttpdFileSystem</classname> Reference

## Introduction



An HttpdFileSystem is an abstraction of a particular
namespace of files. This class is derived and implemented by
various file system providers.



Filesystem/backing store concepts can range
from a fully hierarchical tree with long filenames to a flat
namespace with very contrained naming conventions, or possibly a
single binary image containing discrete chunks of data. Seminole
abstracts filesystem services using an abstract interface
built around the HttpdOpSys,
HttpdFileInfo,
HttpdFile, and
HttpdDirectory objects.
The abstraction is designed to be as generic as possible.
For example, some filesystems have two distinct concepts when
opening up a file:

* Locating the file and computing an internal
  identifier from the name.
* Actually transporting the file data from the storage medium to
  the requesting code.

Seminole separates the concept of the file metadata from the data. This
makes opening a file a two-step process:

- Build a HttpdFileInfo object that is
  attached to the file.
- Open the file based on the HttpdFileInfo
  object and the requested access.


In the case of filesystems where these two concepts are a single
atomic operation, the abstraction layer can simply keep a file name
as part of the HttpdFileInfo object.



There can be any number of file systems present at the same time, all
abstracted by HttpdFileSystem instances.
Instances of this interface serve as factories for
, , and
objects from a file system.

## Public Methods

### <function>FileInfo</function>



int
HttpdFileSystem::FileInfo
const char \*p\_path
HttpdFileInfo &info



This method obtains information about a file named
p\_path and places it into
info. The info
object can then be used to open the file (or directory) for
access.



In addition, the data within the info object
can be queried without the overhead of opening the file.

### <function>Open</function> (file)



int
HttpdFileSystem::Open
const HttpdFileInfo &info
int mode
HttpdFile \*&p\_file



Assuming that IsDir is not true for
info, the associated file is opened. The address
of the opened file system object is placed in
p\_file. For mode, it can
be one of
`HttpdFileSystem::FILE\_READ\_ONLY`
or
`HttpdFileSystem::FILE\_READ\_WRITE`
depending on the desired access.



An error code from is returned.

### <function>Open</function> (directory)



int
HttpdFileSystem::Open
const HttpdFileInfo &info
HttpdDirectory \*&p\_dir



Assuming that IsDir is true for
info, the associated directory is opened
for iteration. The address
of the opened directory object is placed in
p\_file.

An error code from is returned.

## Protected Methods

### <function>CommonFileInfo</function>



int
HttpdFileSystem::CommonFileInfo
const HttpdFileInfo &info



This is a helper routine for subclasses of
HttpdFileSystem. It sets up fields in the
HttpdFileInfo object info
with values for parameters common to all file systems.

## Public Data



This is an abstract interface class and therefore contains no
data members of interest.