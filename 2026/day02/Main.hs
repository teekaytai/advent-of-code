import Data.List (elemIndex)
import Data.Maybe (mapMaybe)

waypoints :: String
waypoints = "oygbvr"

numWaypoints :: Int
numWaypoints = length waypoints

dist :: Int -> Int -> Int
dist from to = (to - from - 1) `mod` numWaypoints + 1

solve :: String -> String
solve input = unlines [show ans1, show ans2]
  where
    ids = mapMaybe (`elemIndex` waypoints) input
    ans1 = sum (zipWith dist (numWaypoints - 1 : ids) ids)
    ans2 = length ids * numWaypoints - (numWaypoints - 1 - minimum ids)

main :: IO ()
main = interact solve
