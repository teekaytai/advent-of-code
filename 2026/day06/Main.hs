import Data.Foldable (find)
import Data.List.NonEmpty (NonEmpty ((:|)))
import Data.List.NonEmpty qualified as NE
import Data.Map.Strict (Map, (!))
import Data.Map.Strict qualified as Map
import Data.Maybe (fromJust)
import Data.Sequence (Seq ((:<|)), (|>))
import Data.Sequence qualified as Seq
import Data.Text (Text)
import Data.Text qualified as T
import Data.Text.IO qualified as T.IO

type Graph = Map Int (NonEmpty Int)

type Point = (Int, Int)

type PointMap = Map Int Point

parseInput :: Text -> Graph
parseInput input =
  Map.fromListWith
    (<>)
    [ (a, b :| [])
    | line <- T.lines input,
      let (u, vs) = parseLine line,
      v <- vs,
      (a, b) <- [(u, v), (v, u)]
    ]
  where
    parseInt = read . T.unpack
    parseLine line =
      case map parseInt (T.split (\c -> c == '-' || c == ',') line) of
        u : vs -> (u, vs)
        [] -> error "unreachable: T.split never returns []"

degree :: Int -> Graph -> Int
degree v graph = length (graph ! v)

getCorner :: Graph -> Maybe Int
getCorner graph = fst <$> find ((== 2) . length . snd) (Map.toList graph)

toPointMap :: Graph -> PointMap
toPointMap graph = bfs topEdge (Seq.fromList (Map.keys topEdge))
  where
    corner = fromJust (getCorner graph)
    getEdgePathLoop edge u i
      | length vs == 2 = edge'
      | otherwise = getEdgePathLoop edge' v (i + 1)
      where
        edge' = Map.insert u (0, i) edge
        vs = graph ! u
        v = fromJust (find (\v' -> Map.notMember v' edge' && degree v' graph < 4) vs)
    v1 = NE.head (graph ! corner)
    topEdge = getEdgePathLoop (Map.singleton corner (0, 0)) v1 1
    bfs points Seq.Empty = points
    bfs points (u :<| q) =
      case find (`Map.notMember` points) (graph ! u) of
        Nothing -> bfs points q
        Just v -> bfs (Map.insert v (r + 1, c) points) (q |> v)
      where
        (r, c) = points ! u

getCentre :: PointMap -> Int
getCentre points = fst . fromJust $ (find ((== (m, m)) . snd) (Map.toList points))
  where
    m = fst (maximum (Map.elems points)) `div` 2

det3 :: (Int, Int, Int) -> (Int, Int, Int) -> (Int, Int, Int) -> Int
det3 (a, b, c) (d, e, f) (g, h, i) =
  a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)

solvePart2 :: PointMap -> Point
solvePart2 points = (r * ax + c * bx + kx, r * ay + c * by + ky)
  where
    -- For sample input
    (x1, y1) = (11, 20)
    (x2, y2) = (10, 22)
    (x3, y3) = (12, 20)
    targetId = 7

    -- (x1, y1) = (47, 30)
    -- (x2, y2) = (29, 59)
    -- (x3, y3) = (56, 35)
    -- targetId = 2026

    (r1, c1) = points ! 1
    (r2, c2) = points ! 2
    (r3, c3) = points ! 3
    d = det3 (r1, c1, 1) (r2, c2, 1) (r3, c3, 1)
    solveEqns z1 z2 z3 = (p1, p2, p3)
      where
        d1 = det3 (z1, c1, 1) (z2, c2, 1) (z3, c3, 1)
        d2 = det3 (r1, z1, 1) (r2, z2, 1) (r3, z3, 1)
        d3 = det3 (r1, c1, z1) (r2, c2, z2) (r3, c3, z3)
        p1 = d1 `div` d
        p2 = d2 `div` d
        p3 = d3 `div` d
    (ax, bx, kx) = solveEqns x1 x2 x3
    (ay, by, ky) = solveEqns y1 y2 y3
    (r, c) = points ! targetId

solve :: Text -> Text
solve input = T.unlines [T.show ans1, T.show ans2]
  where
    graph = parseInput input
    points = toPointMap graph
    ans1 = getCentre points
    ans2 = solvePart2 points

main :: IO ()
main = T.IO.interact solve
