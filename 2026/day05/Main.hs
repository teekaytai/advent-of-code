{-# LANGUAGE LambdaCase #-}

import Data.Char (digitToInt)
import Data.IntSet qualified as Set
import Numeric (showOct)

data Button
  = Append Int
  | Mul Int
  | Div Int
  | Replace Char Char
  | Oct
  | Backspace

parseButton :: String -> Button
parseButton = \case
  ['[', d, ']'] -> Append (digitToInt d)
  ['[', '*', d, ']'] -> Mul (digitToInt d)
  ['[', '/', d, ']'] -> Div (digitToInt d)
  ['[', a, '-', '>', b, ']'] -> Replace a b
  "[oct]" -> Oct
  "[bksp]" -> Backspace
  btn -> error ("Unknown button: " ++ btn)

apply :: Button -> Int -> Int
apply btn x =
  case btn of
    Append d -> x * 10 + d
    Mul d -> x * d
    Div d -> x `div` d
    Replace from to -> read (map (\c -> if c == from then to else c) (show x))
    Oct -> read (showOct x "")
    Backspace -> x `div` 10

bfs :: Int -> [Button] -> Int
bfs maxIterations buttons = loop 0 (Set.singleton 0) [0]
  where
    loop i seen queue
      | i == maxIterations || null queue = Set.foldl' (+) 0 seen
      | otherwise = loop (i + 1) seen' queue'
      where
        (seen', queue') =
          foldl'
            ( \(s, q) v ->
                if Set.member v s
                  then (s, q)
                  else (Set.insert v s, v : q)
            )
            (seen, [])
            [v | u <- queue, btn <- buttons, let v = apply btn u, v < 10000]

solvePart1 :: [Button] -> Int
solvePart1 = bfs 3

solvePart2 :: [Button] -> Int
solvePart2 = bfs maxBound

solve :: String -> String
solve input = unlines [show ans1, show ans2]
  where
    buttons = map parseButton (words input)
    ans1 = solvePart1 buttons
    ans2 = solvePart2 buttons

main :: IO ()
main = interact solve
