#In the name of God 
import circular_buffer
def test_circularbuffer():
    circular_buffer.set_buffer_size(5)
    circular_buffer.enqueue(1)
    circular_buffer.enqueue("2")
    circular_buffer.enqueue(3)
    
    assert circular_buffer.dequeue()==1
    circular_buffer.enqueue(4)
    circular_buffer.enqueue(5)
    circular_buffer.enqueue(6)
    circular_buffer.enqueue(7)
    assert circular_buffer.dequeue()==3
test_circularbuffer()