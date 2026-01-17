"""
------------------------------------------------------------------------
[Visualizations of data trees and answers to questions for part 7 of lab 8.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-03-08"
------------------------------------------------------------------------
"""

"""
DATA1 Tree:

A
 \
  B
   \
    C
     \
      D
       \
        E
         \
          F
           \
            G
             \
              H
               \
                I
                 \
                  J
                   \
                    K
                     \
                      L
                       \
                        M
                         \
                          N
                           \
                            O
                             \
                              P
                               \
                                Q
                                 \
                                  R
                                   \
                                    S
                                     \
                                      T
                                       \
                                        U
                                         \
                                          V
                                           \
                                            W
                                             \
                                              X
                                               \
                                                Y
                                                 \
                                                  Z
                          


DATA2 Tree:
              M
        /             \
       F               T
   /       \        /     \
  C        J       P       W
 / \      / \   /    \   /  \
A  D     H  K  N     R  U    Y
\   \   /\   \  \   /\   \   /\
 B   E G I    L  O Q S   V  X  Z


DATA3 Tree:

                E
        /              \
       A                T
        \            /     \
         D          O       U
        /         /   \      \
       C        I      S      Y
      /       /  \    /      / \
     B       H     N R      W  Z
            /     / /      /\
           F     L P      V  X
            \    /\ \
            G   K M  Q
               /
              J





Which of these three is the most inefficient tree? Why?
DATA1 is the most inefficient tree because it functions like a linear list which is the worst case for efficiency having an average time complexity of O(n).


Which of these is likely to be the most efficient tree?
DATA2 is likely to be the most efficient tree since the data is in order of splitting and it will behave like a binary search.
This means that the maximum height of the DATA2 tree will also be the lowest of the tree, likely requiring the you to traverse the fewest nodes on average to find any specific letter.


How could you (theoretically) figure that out?
You could figure out which tree is the most efficient by calculating the average time complexity to retrieve values for each of the three trees.
The tree with the lowest average time complexity for retrieval would then be the most efficient tree to find any specific letter.
"""