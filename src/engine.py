import chess,random
b=chess.Board()
while 1:
 c=input().split()
 if not c:continue
 if c[0]=="uci":print("id name 1kochess\nuciok")
 elif c[0]=="isready":print("readyok")
 elif c[0]=="ucinewgame":b=chess.Board()
 elif c[0]=="position":
  b=chess.Board() if c[1]=="startpos" else chess.Board(" ".join(c[2:8]))
  i=2 if c[1]=="startpos" else 8
  if len(c)>i and c[i]=="moves":
   for m in c[i+1:]:b.push_uci(m)
 elif c[0]=="go":
  print("bestmove",random.choice(list(b.legal_moves)) if not b.is_game_over() else "0000",flush=True)
 elif c[0]=="quit":break
