import Data.Complex (Complex ((:+)))
import Data.Foldable (find)
import Data.Map.Strict (Map, (!))
import Data.Map.Strict qualified as Map
import Data.Maybe (maybeToList)

type Vec2D = Complex Double

data Row = Row {coeffs :: Map String Double, constant :: Vec2D}

parseCoord :: String -> Double
parseCoord ('+' : x) = read x
parseCoord x = read x

parseVec :: String -> Vec2D
parseVec v = case break (== ',') v of
  (x, ',' : y) -> parseCoord x :+ parseCoord y
  _ -> error ("Cannot parse vector: " ++ v)

parseLine :: String -> Row
parseLine line = case words line of
  [loc, "is", "at", v] -> row [(loc, 1)] (parseVec v)
  [loc1, "is", v, "from", loc2] -> row [(loc1, 1), (loc2, -1)] (parseVec v)
  [loc1, "is", "between", loc2, "and", loc3] -> row [(loc1, 2), (loc2, -1), (loc3, -1)] 0
  _ -> error ("Unknown description: " ++ line)
  where
    row terms = Row (Map.fromList terms)

parseInput :: String -> [Row]
parseInput = map parseLine . lines

approxZero :: Double -> Bool
approxZero z = abs z < 1e-9

divRow :: Double -> Row -> Row
divRow k (Row cs v) = Row (fmap (/ k) cs) (fmap (/ k) v)

eliminate :: String -> Row -> Row -> Row
eliminate pivot (Row pivotCs pivotV) row@(Row cs v) =
  case Map.lookup pivot cs of
    Nothing -> row
    Just k ->
      Row
        (Map.filter (not . approxZero) (Map.unionWith (+) cs (fmap (negate . (k *)) pivotCs)))
        (v - (fmap (k *)) pivotV)

gaussJordan :: [Row] -> Map String Row
gaussJordan = go Map.empty
  where
    go rref [] = rref
    go rref (row : rest) =
      case find (not . approxZero . snd) (Map.toList (coeffs row)) of
        Nothing -> go rref rest
        Just (pivot, v) -> go (Map.insert pivot row' rref') rest'
          where
            row' = divRow v row
            rref' = fmap (eliminate pivot row') rref
            rest' = map (eliminate pivot row') rest

roundInt :: Double -> Int
roundInt = round

showVec :: Vec2D -> String
showVec (x :+ y) = show (roundInt x) ++ "," ++ show (roundInt y)

solve :: String -> String
solve input = unlines (map showVec (ans1 : maybeToList ans2))
  where
    system = parseInput input
    rref = gaussJordan system
    ans1 = constant (rref ! "SHOVEL")
    ans2 = constant <$> Map.lookup "X" rref

main :: IO ()
main = interact solve
