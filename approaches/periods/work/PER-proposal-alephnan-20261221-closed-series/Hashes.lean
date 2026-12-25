import Cache.Hashing
open Lean Cache IO Hashing
def main (args : List String) : IO Unit := CacheM.run do
  let memo ← getHashMemo ∅
  let mods := args.map (·.toName)
  for m in mods do
    unless memo.hashMap.contains m do throw (IO.userError s!"No hash for {m}")
  let sub ← memo.filterByRootModules mods
  for (n,v) in sub.toArray do
    IO.println s!"{n} {v.asLTar}"
