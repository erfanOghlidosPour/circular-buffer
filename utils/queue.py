#In the name of God
all_data=[]
index_queue=None
queue=None
def add_queue():
    global all_data
    all_data.append([])
def set_queue(index : int):
    global all_data , queue , index_queue
    queue=all_data[index]
    index_queue=index
def enqueue(data):
    global all_data,queue,index_queue
    queue.insert(0,data)
    all_data[index_queue]=queue

def dequeue():
    global all_data , queue, index_queue
    if len(queue)==0:
        return None
    data = queue[-1]
    queue=queue[0:len(queue)-1]
    all_data[index_queue]=queue
    return data