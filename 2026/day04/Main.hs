import Data.Array.Base (UArray, bounds, listArray, (!))
import Data.List (find)
import Data.Maybe (fromMaybe)

consistent :: String -> Bool
consistent cs = case filter (/= '?') cs of
  [] -> True
  c : rest -> all (== c) rest

isKPeriodic :: UArray Int Char -> Int -> Bool
isKPeriodic barcode k = all consistent [[barcode ! j | j <- [i, i + k .. hi]] | i <- [0 .. k - 1]]
  where
    (_, hi) = bounds barcode

findMinPeriod :: String -> Int
findMinPeriod barcode = fromMaybe len (find (isKPeriodic barcodeArr) [1 .. len - 1])
  where
    len = length barcode
    barcodeArr = listArray (0, length barcode - 1) barcode

solve :: String -> String
solve input = unlines [show ans1, show ans2]
  where
    barcodes = lines input
    ans1 = sum (map findMinPeriod barcodes)
    ans2 = findMinPeriod (concat barcodes)

main :: IO ()
main = interact solve
