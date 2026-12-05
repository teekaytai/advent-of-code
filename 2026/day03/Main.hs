import Data.Array.Unboxed (UArray, assocs, bounds, listArray, (!))
import Data.Maybe (listToMaybe)

type Pos = (Int, Int)

type Grid = UArray Pos Char

tree :: Char
tree = '#'

parseInput :: String -> Grid
parseInput input = listArray ((1, 1), (h, w)) (concat rows)
  where
    rows = lines input
    h = length rows
    w = maybe 0 length (listToMaybe rows)

isTree :: Grid -> Pos -> Bool
isTree grid pos = grid ! pos == tree

treePositions :: Grid -> [Pos]
treePositions grid = [pos | (pos, cell) <- assocs grid, cell == tree]

solvePart1 :: Grid -> Int
solvePart1 grid =
  length
    [ ()
    | (r, c) <- treePositions grid,
      sz <- [1 .. min (h - r) (w - c)],
      all (isTree grid) [(r, c + sz), (r + sz, c), (r + sz, c + sz)]
    ]
  where
    (_, (h, w)) = bounds grid

solvePart2 :: Grid -> Int
solvePart2 grid =
  length
    [ ()
    | (r, c) <- treePositions grid,
      d1 <- [0 .. min (h - r) (c - 1)],
      d2 <- [1 .. min (w - c) (h - r - d1)],
      all (isTree grid) [(r + d1, c + d2), (r + d1 + d2, c + d2 - d1), (r + d2, c - d1)]
    ]
  where
    (_, (h, w)) = bounds grid

solve :: String -> String
solve input = unlines [show ans1, show ans2]
  where
    grid = parseInput input
    ans1 = solvePart1 grid
    ans2 = solvePart2 grid

main :: IO ()
main = interact solve
