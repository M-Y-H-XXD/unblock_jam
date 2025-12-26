import queue
priorityqueue = queue.PriorityQueue()
priorityqueue.put((2,{1:'go'}))
priorityqueue.put((1,{2:'co'}))
priorityqueue.put((3,{5:'m'}))
for i in range(3):
    i=priorityqueue.get()
    print('i=',i)