import Data.Array.Unboxed (UArray, bounds, listArray, (!?))
import Data.List (unsnoc)

parseInput :: String -> (UArray Int Char, Int, Int)
parseInput input =
  case map ((fmap snd) . unsnoc . words) (lines input) of
    [Just seed, Just start, Just len] ->
      let l = length seed
       in (listArray (0, l - 1) seed, read start - 1, read len)
    _ -> error ("Malformed input: " ++ input)

passwordRange :: UArray Int Char -> Int -> Int -> String
passwordRange seed start len = map passwordAt [start .. start + len - 1]
  where
    n = snd (bounds seed) + 1
    passwordAt pos = case seed !? pos of
      Just c -> c
      Nothing -> passwordAt (2 * largestTriangle - remainder)
        where
          i = pos - n
          largestTriangle = floor ((sqrt (fromIntegral (8 * i + 1)) - 1) / 2 :: Double)
          remainder = i - largestTriangle * (largestTriangle + 1) `div` 2

solve :: String -> String
solve input = unlines [ans1, ans2]
  where
    (seed, start, len) = parseInput input
    ans1 = passwordRange seed start len
    ans2 = passwordRange seed (start + 100000000000000) len

main :: IO ()
main = interact solve
