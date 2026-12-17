# <classname>HttpdContentSink</classname> Reference

## Introduction



The HttpdContentSink implements the interface
of . Data written to the
HttpdContentSink is buffered up in memory for later
use.



The most common use is to direct the output of an operation such that the
output data is queued for later transmission. In fact, once stored within
the HttpdContentSink the data can be sent multiple
times.



Another common use of HttpdContentSink is to
buffer up data so that a correct `Content-length`
header can be sent as the result of an HTTP request.




Only the methods in addition to those that are part of the abstract
interface are documented here.

## Public Methods

### <function>ContentLength</function>



size\_t
HttpdContentSink::ContentLength



This function returns the number of bytes queued in the
HttpdContentSink at the current moment.

### <function>SendData</function>



int
HttpdContentSink::SendData
HttpdWritable \*p\_data



This function writes the queued data to the interface specified by
p\_data.



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ).