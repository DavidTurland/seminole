# <classname>HttpdDataSource</classname> Reference

## Introduction



The HttpdDataSource is a base class that represents
a source of data. Examples are things like flash chips, files, and memory
buffers.

## Public Methods

### <function>ReadAt</function> (Generic)



int
HttpdDataSource::ReadAt
void \*p\_data
size\_t sz
unsigned long offset



This pure virtual function is the interface for reading data from
the source. On success, sz bytes are written
to the buffer pointed to by p\_data starting at
offset bytes from the start of the data from the
source.



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ).

### <function>ReadAt</function> (unsigned long)



int
HttpdDataSource::ReadAt
unsigned long &val
unsigned long offset



This method reads an unsigned long value (at least 32-bits in length)
from the source starting at offset offset from
the start of the data in the source.



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ).

### <function>ReadAt</function> (unsigned short)



int
HttpdDataSource::ReadAt
unsigned short &val
unsigned long offset



This method reads an unsigned short value (at least 16-bits in length)
from the source starting at offset offset from
the start of the data in the source.



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ).

### <function>AddressOf</function>



const void \*
HttpdDataSource::AddressOf
unsigned long offset
size\_t sz



Some sources of data are accessible directly via a memory address.
For those kinds of sources this method allows access to the memory
space. If a HttpdDataSource does not support
access via a pointer this function can safely return
`NULL` and the data will be accessed using the
ReadAt methods.



If the data can be mapped for sz bytes
starting at offset from the start of the data in
the source, the mapped address should be returned. The returned address
should be valid until ReleaseAddress is called on
the returned pointer.



This function should only be implemented for cases where access through
a pointer would be faster than calls to ReadAt.
For example, allocating a buffer and reading the contents of a file into
it is not really any more efficient than having the data read into a
buffer provided to ReadAt.



However, something like a Disk-On-Chip with a memory-mapping window
would be appropriate.

### <function>ReleaseAddress</function>



void
HttpdDataSource::ReleaseAddress
const void \*p\_addr



This method releases any resources associated with a mapped address
obtained from AddressOf.