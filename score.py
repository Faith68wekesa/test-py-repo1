import math
def minimax (curDepth, nodeindex,maxTurn,scores,targetDepth):
    #base : targetDepth reached
    if(curDepth==targetDepth):
        return scores[nodeindex]
    if(maxTurn):
        return max(minimax(curDepth + 1,nodeindex *2,False,scores,targetDepth),minimax(curDepth+1,nodeindex*2+1,False,scores,targetDepth))
    else:
        return min(minimax(curDepth+1,nodeindex*2,True,scores,targetDepth),minimax(curDepth+1,nodeindex*2+1,True,scores,targetDepth))
    #driver code
    scores = [3, 5, 2, 9, 12, 5, 23, 23]
 
treeDepth = math.log(len(scores), 2)
 
print("The optimal value is : ", end = "")
print(minimax(0, 0, True, scores, treeDepth))

Output: 
The optimal value is:  12
Time complexity : O(bd) where b is the branching factor and d is count of depth or ply of graph or tree.
Space Complexity : O(bd) where b is branching factor into d is maximum depth of tree similar to DFS.


    
    
                             
                            
    

           
            
