"""_summary_
Problem
  
Merge K Sorted Linked Lists
Given k linked lists where each one is sorted in the ascending order, merge all of them into a single sorted linked list.

Example
{
"lists": [
[1, 3, 5],
[3, 4],
[7]
]
}
Output:

[1, 3, 3, 4, 5, 7]
Notes
Constraints:

0 <= k <= 104
0 <= length of any given linked list <= 103
-109 <= node values <= 109
Sum of the lengths of all given lists won't exceed 105.
"""
import heapq

"""

For your reference:
class LinkedListNode:
    def __init__(self, value):
        self.value = value
        self.next = None
"""
class LinkedListNode:
    def __init__(self, value):
        self.value = value
        self.next = None

def merge_k_lists(lists):
    """
    Args:
     lists(list_LinkedListNode_int32)
    Returns:
     LinkedListNode_int32
    """
    # Write your code here.
    # print(type(lists))
    # print(lists.display())
    # view_llist(lists[0])
    # print(lists[0].value)
    if(len(lists) < 1):
        return None
    min_heap=[]
    for i in range(len(lists)):
        if(lists[i] != None):
            try:
                while(lists[i].value != None):
                    heapq.heappush(min_heap, lists[i].value)
                    # print(lists[i].value)
                    lists[i] = lists[i].next
            except:
                continue
                
    #             # list[i] = list[i].next
    # # print(heapq.heappop(min_heap))
    try:
        val = heapq.heappop(min_heap)
    except: 
        return None
    # print(val)
    # if val == None:
    #     return None
    # print(val)
    ret_llist= LinkedListNode(val)
    currentNode = ret_llist
    while min_heap:
        val = heapq.heappop(min_heap)
        # print(val)
        currentNode.next = LinkedListNode(val)
        currentNode = currentNode.next
    # new_llist = lists[0]
    # for i in range(1, len(lists)):
    #     add_llist(new_llist, lists[i])
    
    # # for i in range(1, len(lists)):
    # #     new_llist=add_llist(new_llist, lists[i])
    # min_heap=[]
    # currentNode= new_llist
    # while currentNode:
    #     if(currentNode.value != None):
    #         # print(currentNode.value)
    #         heapq.heappush(min_heap, currentNode.value)
    #         currentNode = currentNode.next
    # ret_llist = LinkedListNode('')
    # currentNode = ret_llist
    # while min_heap:
    #     val = heapq.heappop(min_heap)
    #     print(val)
    #     currentNode.value = val
    #     currentNode = currentNode.next
        
    return ret_llist
            
    
    return None
def view_llist(head):
    currentNode = head
    while currentNode.next!= None:
        print(currentNode.value)
        currentNode = currentNode.next
    print(currentNode.value)