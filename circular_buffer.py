#In the name of God
from utils import queue
queue.add_queue()
queue.set_queue(0)
buffer_size=10
data_size=0
def set_buffer_size(number):
    global buffer_size
    if number>0:
        buffer_size=number
def enqueue(data):
    global buffer_size , data_size
    if data_size>=buffer_size:
        queue.dequeue()
        data_size-=1
    queue.enqueue(data)
    data_size+=1
def dequeue():
    global data_size
    if data_size!=0:
        data_size-=1
    return queue.dequeue()