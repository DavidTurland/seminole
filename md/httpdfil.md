# <classname>HttpdFile</classname> Reference

## Introduction



An HttpdFile object represents a valid file
handle suitable for performing
I/O operations on. Its semantics are as
consistent as possible across heterogenous platforms, and this
class should be used to perform file-related tasks in a portable
manner.

## Public Methods

### <function>Read</function>



int
HttpdFile::Read
void \*p\_buffer
size\_t &sz



Read sz bytes
from the parent HttpdFile object, and store
the result in the storage pointed to by p\_buffer.



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ). sz is updated to reflect the actual
number of bytes read. If end-of-file is reached, success is
returned and sz is set to
`0`.

### <function>Write</function>



int
HttpdFile::Write
const void \*p\_buffer
size\_t sz



Write sz bytes from the
storage pointed to by p\_buffer to the parent
HttpdFile object.



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ). If successful, all bytes were written
by Write().

### <function>Seek</function>



int
HttpdFile::Seek
long offset
int whence



Change the current position of the seek pointer associated with
the parent HttpdFile. If whence is set to
FILE\_SEEK\_START, offset represents the new absolute
position of the seek pointer. A value of
FILE\_SEEK\_CUR adds offset to the seek pointer's current
position. FILE\_SEEK\_END adds offset to the size of the file and sets
the seek pointer to that value.



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ).

## Public Data



Other than the constants mentioned in the
Seek() entry, HttpdFile
contains no publically available data members.