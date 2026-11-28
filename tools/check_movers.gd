extends SceneTree

## Headless mover check for a stored world: loads its entity document and manifest into GSMapIO, starts the map, sends every mover its
## start input and reports which ones changed pose, plus the logic entities (timers, relays, path_tracks) that loaded.
## Run: godot --headless --path <dot-map> --script tools/check_movers.gd -- <worlds/cp-train> <cp-train>


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var dir: String = args[0]
	var id: String = args[1]
	var doc: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("%s/%s.doc.json" % [dir, id]))
	var man: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("%s/%s.json" % [dir, id]))
	var io := GSMapIO.new()
	io.rate = 20
	io.rng_seed = 3
	var res: GSResult = io.load_document(doc)
	print("%s: %d entities loaded ok=%s" % [id, io.entities.size(), res.ok])
	var kinds := {}
	for e in io.entities:
		var c: String = e.classname
		kinds[c] = int(kinds.get(c, 0)) + 1
	var logic := {}
	for c: String in kinds:
		if c.begins_with("logic_") or c.begins_with("math_") or c == "path_track" or c.begins_with("func_"):
			logic[c] = kinds[c]
	print("  classes: %s" % str(logic))
	var ents := GSMapEntities.from_manifest(man)
	print("  movers bound: %d" % io.bind_movers(ents.movers))
	io.start()
	var movers: Array = []
	for m: GSMapMover in ents.movers:
		var n := io.entity_of(m.entity) as GSMapMoverNode
		if n != null:
			movers.append([m, n])
	var before := {}
	for p in movers:
		before[p[0].entity] = _pose(p[1], io)
	for p in movers:
		var m: GSMapMover = p[0]
		(p[1] as GSMapMoverNode).accept(io, "StartForward" if m.kind == "path" else "Open", "", null, null)
	var seen := {}
	for t in range(0, 40):
		io.advance(20)
		for p in movers:
			if not _pose(p[1], io).is_equal_approx(before[p[0].entity]):
				seen[p[0].entity] = true
	var still: Array = []
	for p in movers:
		var m: GSMapMover = p[0]
		if not seen.has(m.entity):
			still.append("%s#%d %s %s" % [m.classname, m.entity, m.kind, m.targetname])
	print("  movers that changed pose in 40 s: %d of %d" % [seen.size(), movers.size()])
	for s in still:
		print("  STILL  %s" % s)
	quit(0 if not seen.is_empty() else 1)


func _pose(n: GSMapMoverNode, io: GSMapIO) -> Vector3:
	return Vector3(n.fraction_at(io.now, io.rate), n.angle_at(io.now, io.rate), n.path_at(io.now, io.rate))
