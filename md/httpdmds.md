# <classname>HttpdMemoryDataSource</classname> Reference

## Introduction



The HttpdMemoryDataSource is a class that
abstracts an addressable region of memory as a data source
(see ).




Only the methods in addition to those that are part of the abstract
interface are documented here.

## Public Methods

### <function>HttpdMemoryDataSource</function>



HttpdMemoryDataSource::HttpdMemoryDataSource
void \*p\_data
size\_t sz



This function initializes a memory data source that points to
p\_data and is sz bytes
in length.