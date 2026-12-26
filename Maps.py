import CollisionClasses as C
BRICKS = {"B": C.Breakable, "T": C.TougherBrick,"S": C.SuperBrick,"W": C.WeirdBrick,"WE":C.WeirderBrick,"SD":C.SuperDuperBrick,"C":C.ComboBrick}

def load_map(layout):
    bricks = []
    for row_index, row in enumerate(layout):
        for col_index, tile in enumerate(row):
            if tile in BRICKS:
                pos = (col_index*C.TileSize + C.TileSize//2, row_index*C.TileSize + C.TileSize//2)
                bricks.append(BRICKS[tile](pos=pos))
    return bricks
            
                
Map1 = [["SD" if i % 2 ==0 else "S" for i in range(10)],[],
        ["C" if i % 2 !=0 else "" for i in range(10)],
        ]
Map2 = [["T" if i % 2 ==0 else "T" for i in range(7)],
        ["T" if i % 2 !=0 else " " for i in range(7)]]
Map3 = [["T"]*3 for _ in range(2)] + [["T"]*7]

Maps = [Map1,Map2,Map3]