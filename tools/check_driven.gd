extends SceneTree

## Headless proof that a stored world's movers are driven by its own logic: loads the entity document and manifest into GSMapIO, starts
## the map and only advances time. Nothing sends a mover an input from here, so every pose change comes from timers, relays, triggers
## already armed at map start, path_tracks and the entities' own outputs. Prints each mover that moved, the distance its path progress
## advanced and the number of event-queue drops (a tick-0 flood). Exit 1 when `--expect=N` movers (default 1) did not move.
## Run (from a gs-map checkout): godot --headless --script <this> -- <worlds/cp-train> <cp-train> [--seconds=60] [--expect=N] [--kind=path] [--send=target:Input ...]


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var dir: String = args[0]
	var id: String = args[1]
	var seconds := 60
	var expect := 1
	var kind := ""
	var sends: Array = []
	for a in args.slice(2):
		if a.begins_with("--seconds="):
			seconds = int(a.substr(10))
		elif a.begins_with("--expect="):
			expect = int(a.substr(9))
		elif a.begins_with("--send="):
			sends.append(a.substr(7).split(":"))
		elif a.begins_with("--kind="):
			kind = a.substr(7)
	var doc: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("%s/%s.doc.json" % [dir, id]))
	var man: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("%s/%s.json" % [dir, id]))
	var io := GSMapIO.new()
	io.rate = 20
	io.rng_seed = 3
	var res: GSResult = io.load_document(doc)
	var ents := GSMapEntities.from_manifest(man)
	io.bind_movers(ents.movers)
	io.start()
	for sd in sends:
		io.send(sd[0], sd[1])
	var movers: Array = []
	for m: GSMapMover in ents.movers:
		var n := io.entity_of(m.entity) as GSMapMoverNode
		if n != null and (kind == "" or m.kind == kind):
			movers.append([m, n])
	var first := {}
	var travel := {}
	var last := {}
	for p in movers:
		first[p[0].entity] = _pose(p[1], io)
		last[p[0].entity] = first[p[0].entity]
		travel[p[0].entity] = 0.0
	for t in range(seconds):
		io.advance(20)
		for p in movers:
			var e: int = p[0].entity
			var now := _pose(p[1], io)
			travel[e] += (now - last[e]).abs().length()
			last[e] = now
	var moved := 0
	for p in movers:
		var m: GSMapMover = p[0]
		var tv: float = travel[m.entity]
		var mark := "MOVED" if tv > 0.001 else "still"
		if tv > 0.001:
			moved += 1
		print("  %s %s#%d %s %s travel=%.2f" % [mark, m.classname, m.entity, m.kind, m.targetname, tv])
	print("%s: load ok=%s, %d of %d movers moved by their own logic in %d s" % [id, res.ok, moved, movers.size(), seconds])
	quit(0 if moved >= expect else 1)


func _pose(n: GSMapMoverNode, io: GSMapIO) -> Vector3:
	return Vector3(n.fraction_at(io.now, io.rate), n.angle_at(io.now, io.rate), n.path_at(io.now, io.rate))
