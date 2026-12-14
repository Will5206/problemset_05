# CMPS 6610 Problem Set 05
## Answers


**Name:**___Will Silver Wagman


## 1. Shortest shortest paths


**1b) (4 pts)** Work and span 



The algorithm is dijkstra with priority(weight, num edges)  insteadof weight alone. comparing two pairs is O(1) -so the bounds are the same
as dijkstra. each edge causes at most one heappush so the heap holds at most |E| items and each push or pop costs O(log|E|).

work: O(|E| log |E|)

span: O(|E| log |E|)

the algorithm is sequential becuase each pop depends on the pushes before it.


## 2. Expression Trees


**2a) (3 pts)** Expression tree algorithm with work and span



scan the tokens left to right with two stacks: one of subtrees and one of operators

literal: push a leaf node onto the subtree stack, then reduce
operator: push it onto the operator stack
"(": push "(" onto the operator stack
")": pop the matching "(" from the operator stack adn then reduce

reduce: if the top of the operator stack is an operator (not "(") then pop it and then pop the right and left subtrees and push a new node with that operator and those two children

At the end the subtree stack holds one tree -  T_E

work: each token is pushed and popped O(1) times so O(n).
span: the scan is sequential, so O(n)

**2b) (2 pts)** Corresponding arithmetic expression work and span?




evaluate recursively: a leaf returns its constant or its variable's value

an internal node evaluates its left and right subtrees in parallel and applies its operator to the two resutls.

work: each node is visited once with O(1) work so O(n)

span: O(h) where h is the height of the tree. this is O(logn) if the tree is balanced and O(n) in the worst case 

for example (((a+b)+c)+d)+....

**2c) (2 pts)** work/span to update a previously computed value



you store the computed value at every internal node during evaluation. when one variable changes, only the nodes on the path from that leaf to the root have a different value, so recompute just those, bottom to top using the stored value of the other child at each step.

work: O(h)
span: O(h) because each node on the path needs its child's new value.
this is O(logn) for a balanced tree and O(n) in the worst case.


## 3. Improving Dijkstra


**3a) (2 pts)** Maximum depth of a $d$-ary heap




a d-ary heap of depth h holds at most 1+d +d^2+ .... +d^h =(d^(h+1) -1)/(d-1) elements and every level except the last is full so with n elements the maximum depth is then O(log_dn) =O(logn/logd)



**3b) (3 pts)** Work done by `delete-min` and `insert` operations in a $d$-ary heap.

insert: the new element swaps upward, with one comparison (against its parent) per level.

work: O(log_d n).

delete-min - the element at the root swaps downward and at each level it has to find find the smallest of d children which costs O(d)


work is O(d*log_dn)

**3c) (3 pts)** New bound on the work for Dijkstra's using $d$-ary heap 


assume the heap holds at most one entry per vertex -updating a vertex's priority is a swap upward, the same cost as insert. 

then there are at most |V| delete-mins and at most |E| inserts/updates on a heap of size at most |V|

delete-min:|V|*O(d*log_d|V|)
insert: |E|*O(log_d |V|)

Work: O(|V|*d*log_d|V|+|E|*log_d |V|)



**3d) (3 pts)** What value of $d$ yields an overall running time of $O(|E|)$?
 



choose d =|E|/|V|= |V|^epsilon. then log_d|V| =1/epsilon <-which is a constant

delete-min:|V|*|V|^epsilon*(1/epsilon) = |E|/epsilon
insert:|E|*(1/epsilon)= |E|/epsilon

total is O(|E|) because epsilon is a constant.







## 4. All-pairs shortest paths using Dynamic Programming

**4a) (2 pts)** Consider the following graph with 3 vertices.

![apsp_example.jpg](apsp_example.jpg)

Compute $\mathit{APSP}(i, j, k)$ for all $i, j, k$.




the graph is undirected and the edge of weight -2 is negative so i count simple paths only. APSP(i,j,k) is symmetric and
APSP(i,i,k) =0 for all k.

k =0 (may pass through vertex 0):
     j=0  j=1  j=2
i=0    0   -2    2
i=1   -2    0    0
i=2    2    0    0

APSP(1,2,0) =0 by the path 1-0-2 (-2 +2), better than the edge 1.

k =1 (may pass through vertices 0, 1):
     j=0  j=1  j=2
i=0    0   -2   -1
i=1   -2    0    0
i=2   -1    0    0

APSP(0,2,1) =-1 by the path 0-1-2 (-2+1)- better than the edge 2.

k =2 (may pass through vertices 0,1,2):
     j=0  j=1  j=2
i=0    0   -2   -1
i=1   -2    0    0
i=2   -1    0    0

nothing changes and routing through vertex 2 doesn't help









**4b) (3 pts)** Relationship between $\mathit{APSP}(i, j, 1)$ and
$\mathit{APSP}(i, j, 2)$. Can you write $\mathit{APSP}(i, j, 2)$ in
terms of $\mathit{APSP}(i, j, 0)$ and $\mathit{APSP}(i, j, 1)$ only?




yes:
here APSP(i,j,2) =APSP(i,j,1) for every pair and in general
APSP(i,j,2)<=APSP(i,j,1) because allowing vertex 2 can only add
options

the shortest path with vertices 0....2 allowed either does not use vertex 2 or goes from i to 2 and then from 2 to j using only vertices 0...1 in between so APSP(i,j,2) can be written using only values from the k =1 table --which are themselves built from the k = 0 table:
APSP(i,j,2) =min( APSP(i,j,1),APSP(i,2,1)+APSP(2,j,1))

this assumes no negative cycles. In this graph the undirected -2 edge is one, so the formula is applied only for i !=j with APSP(i,i,k)=0.





**4c) (3 pts)** Generalize your observation from b) above to give an optimal substructure property for $\mathit{APSP}(i, j, k).$


APSP(i,j,k) =min( APSP(i,j,k-1),APSP(i,k,k-1) +APSP(k,j,k-1))

base case is(no intermediate vertices allowed):
0 if i =j, w(i,j) if the edge exists, infinity otherwise

assuming no negative cycles the shortest i-to-j path using
vertices 0...k either avoids k so it is APSP(i,j,k-1) or passes through k exactly once

in the second case it splits into an i-to-k path and a
k-to-j path that use only vertices 0...k-1 in between and each piece must must itself be a shortest such path -if either piece could be replaced by a shorter onet then the whole path would get shorter.


**4d) (3 pts)** How many distinct subproblems will be computed from scratch, and
what is the resulting work of this dynamic programming algorithm?



there are n choices for each of i, j, and k, so n^3 distinct subproblems (plus n^2 base cases). with memoization each is computed once and each takes O(1) work ( one min of two values that are already in the table)

work is O(n^3)




**4e) (3 pts)** Compare the work of this algorithm against that of just running
Dijkstra $n$ times. Is our dynamic programming algorithm better than this?



running Dijkstra n times costs n *O(|E|log|E|) =O(n|E|log|E|).

sparse graph, |E| = O(n):O(n^2 log n) -> better than O(n^3)
dense graph, |E| = O(n^2):O(n^3 log n) -> worse than O(n^3).

so the dynamic programming algorithm is better only for dense graphs (roughly when |E| log|E| >n^2)





## 5. Spanning trees

**5a) (3 pts)** Is a solution to MST guaranteed to be a solution to MMET? Why or why not?



yes -> every MST is also an MMET.

hewe's a proof:
let T be an MST whose heaviest edge e has weight w and suppose
some spanning tree T' has maximum edge weight less than w. 

Removing e from T splits the vertices into two components. T' is a spanning tree so it has an edge e' connecting those two components and weight(e') <w.

then T -e+e' is a spanning tree with smaller total weight than T which contradicts T being an MST so no spanning tree has a smaller maximum edge and T is an MMET.


**5b) (2 pts)** Suppose that the optimal solution to MST is impossible to use for some reason. Describe an algorithm to instead find the next best tree (pseudo-code or English is fine). That is, return the tree with the next lowest weight. 



1.compute an MST T of G (Kruskal's algorithm).
2. for each edge e in T:
compute an MST T_e of the graph G -e (G with e removed  and skipping e if G -e is not connected
3.return the T_e with the smallest total weight.

correctness - the next best tree is different from T, so it is missing at least one edge e of T. it is therefore a spanning tree of G - e and the best spanning tree of G-e is T_e. then taking the best T_e over all e in T gives the best tree other than T.




**5c) (2 pts)** What is the work of your algorithm?


step 1 is one MST computation-> O(|E| log |E|). 
step 2 runs one MST computation for each of the |V|-1 edges of T

so
Work: O(|V| *|E|*log|E|).
