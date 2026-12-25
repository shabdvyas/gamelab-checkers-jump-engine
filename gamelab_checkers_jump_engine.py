def initial_board():
    board=[['.']*8 for _ in range(8)]
    for r in range(3):
        for c in range(8):
            if (r+c)%2: board[r][c]='b'
    for r in range(5,8):
        for c in range(8):
            if (r+c)%2: board[r][c]='r'
    return board
def moves(board,piece):
    step=-1 if piece=='r' else 1; enemy='b' if piece=='r' else 'r'; quiet=[]; captures=[]
    for r in range(8):
        for c in range(8):
            if board[r][c]!=piece: continue
            for dc in (-1,1):
                nr,nc=r+step,c+dc
                if 0<=nr<8 and 0<=nc<8 and board[nr][nc]=='.': quiet.append(((r,c),(nr,nc)))
                jr,jc=r+2*step,c+2*dc
                if 0<=jr<8 and 0<=jc<8 and 0<=nr<8 and 0<=nc<8 and board[nr][nc]==enemy and board[jr][jc]=='.':
                    captures.append(((r,c),(jr,jc),(nr,nc)))
    return captures or quiet
def jump_chains(board,pos,piece):
    step=-1 if piece=='r' else 1; enemy='b' if piece=='r' else 'r'; chains=[]
    r,c=pos
    for dc in (-1,1):
        mid=(r+step,c+dc); land=(r+2*step,c+2*dc)
        if 0<=land[0]<8 and 0<=land[1]<8 and board[mid[0]][mid[1]]==enemy and board[land[0]][land[1]]=='.':
            new=[row[:] for row in board]; new[r][c]='.'; new[mid[0]][mid[1]]='.'; new[land[0]][land[1]]=piece
            rest=jump_chains(new,land,piece)
            chains.extend([[land]+chain for chain in rest] or [[land]])
    return chains
def main():
    board=initial_board(); print(f'Opening legal moves for red: {len(moves(board,"r"))}')
    demo=[['.']*8 for _ in range(8)]; demo[5][1]='r'; demo[4][2]='b'; demo[2][4]='b'
    chains=jump_chains(demo,(5,1),'r'); best=max(chains,key=len)
    print('Double-jump demo: (5,1) -> '+' -> '.join(map(str,best))+f'  captures {len(best)} pieces')
    assert len(moves(board,'r'))==7 and best==[(3,3),(1,5)]
    print('Self-check passed: 7 opening moves and a legal double jump found.')
if __name__=='__main__': main()
