class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        good = True
        d = {i : [] for i in range(len(board[0]))}
        other_d = {i : [] for i in range(len(board[0]))}

        for ind1, i in enumerate(board):
            seen = set()
            for ind2, j in enumerate(i):
                if j != '.' and (int(j) > 9 or int(j) < 1 or int(j) in seen):
                    good = False
                    print("got it false")
                    break

                if j != '.':
                    seen.add(int(j))
                    d[ind2].append(j)

                    if ind1 < 3:
                        if ind2 < 3:
                            other_d[0].append(j)
                        elif ind2 < 6:
                            other_d[3].append(j)
                        else:
                            other_d[6].append(j)
                    
                    elif ind1 < 6:
                        if ind2 < 3:
                            other_d[1].append(j)
                        elif ind2 < 6:
                            other_d[4].append(j)
                        else:
                            other_d[7].append(j)

                    else:
                        if ind2 < 3:
                            other_d[2].append(j)
                        elif ind2 < 6:
                            other_d[5].append(j)
                        else:
                            other_d[8].append(j)

        if good:
            # print("cheking column wise")
            for i in d:
                ls = d[i]
                if len(ls) != len(set(ls)):
                    good = False
        
        if good:
            # print("cheking 3*3 wise")
            for i in other_d:
                ls = other_d[i]
                if len(ls) != len(set(ls)):
                    good = False
        
        return good
        