import Data.List (sortOn)
import Data.Map.Strict (Map)
import Data.Map.Strict qualified as Map

type Counter a = Map a Int

countItems :: (Ord a) => [a] -> Counter a
countItems = Map.fromListWith (+) . map (,1)

itemsSortedByCount :: Counter a -> [(a, Int)]
itemsSortedByCount = sortOn (snd) . Map.toList

parseInput :: String -> [Int]
parseInput = map read . lines

solve :: String -> String
solve input = unlines [show ans1, show ans2]
  where
    counter = countItems $ parseInput input
    items = itemsSortedByCount counter
    prodFirst3Keys = product . map fst . take 3
    ans1 = prodFirst3Keys (reverse items)
    ans2 = prodFirst3Keys items

main :: IO ()
main = interact solve
