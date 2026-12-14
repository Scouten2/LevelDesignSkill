import json, os, random, shutil, sys
W = os.environ.get("BLIND_W", "/home/user/LevelDesignSkill/level-design-workspace/iteration-1")
B = os.environ.get("BLIND_B", "/tmp/claude-0/s/519416203338/scratchpad/blind")
SC = "/root/.claude/skills/synced/77fe76fe-74b4-4695-898d-d49b1bb30f72_1d584a9d-d5ec-4012-99e5-0bc7b346a660/skill-creator"
for case in sys.argv[1:]:
    rnd = random.Random(case + "-v120")
    order = ["old_skill", "with_skill"]
    rnd.shuffle(order)
    mapping = {"A": order[0], "B": order[1]}
    for lab, cfg in mapping.items():
        d = os.path.join(B, case, lab)
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(d)
        src = os.path.join(W, case, cfg, "outputs")
        for f in os.listdir(src):
            p = os.path.join(src, f)
            if f == "scratch" or f.startswith("."):
                continue
            # skip the user's input files (same in both)
            if os.path.isfile(p) and os.path.exists(os.path.join("/home/user/LevelDesignSkill/skills/level-design/evals", case, "files", f)):
                continue
            (shutil.copytree if os.path.isdir(p) else shutil.copy)(p, os.path.join(d, f))
    json.dump(mapping, open(os.path.join(W, case, "blind_mapping.json"), "w"))
    m = json.load(open(os.path.join(W, case, "eval_metadata.json")))
    prompt = f"""Compare two answers to the same level-design request WITHOUT knowing how they were produced.
First read {SC}/agents/comparator.md and follow it.
- output_a_path: {B}/{case}/A/  (the answer is response.md; other files are deliverables it refers to)
- output_b_path: {B}/{case}/B/
- eval_prompt: {m['prompt']}
- expectations: {json.dumps(m['assertions'])}
Judge as a senior level designer would for the person who asked. Besides correctness and completeness, weigh: is the level idea original rather than a genre default or a copy of a famous level; would it likely be fun and memorable to play; are claims (solvable, reachable, within jump range) actually checked rather than asserted (you may verify with the scripts in /home/user/LevelDesignSkill/level-design-workspace/skill-snapshot/scripts/ or your own code in /tmp/claude-0/s/519416203338/scratchpad/judge-{case}/); can a team build from it; is it clear and free of process noise. Don't reward length for its own sake.
Write your result as JSON (schema in comparator.md) to {W}/{case}/comparison.json, and report the winner and a 2-line reason."""
    open(os.path.join(B, case + "_prompt.txt"), "w").write(prompt)
    print(case, mapping)
