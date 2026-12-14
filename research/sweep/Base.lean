import Std
def check (yes no refs : String) : Bool := Id.run do
  let a := (yes.splitOn " ").foldl (fun (s : Std.HashSet String) x => s.insert x) {}
  let b := (no.splitOn " ").foldl (fun (s : Std.HashSet String) x => s.insert x) {}
  for k in refs.splitOn " " do
    let v := k.drop 1
    if k.startsWith "+" then
      if !a.contains v then return false
    else if k.startsWith "-" then
      if a.contains v || b.contains v then return false
    else
      if !b.contains v || a.contains v then return false
  return true
