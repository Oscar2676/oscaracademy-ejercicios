import zipfile, re, shutil
src, dst = "base.pptx", "Integral_de_Riemann.pptx"
zin = zipfile.ZipFile(src)
def sid(xml, name):
    return re.search(r'<p:cNvPr id="(\d+)" name="%s"' % re.escape(name), xml).group(1)
class Ids:
    n = 2
    def nx(s): s.n += 1; return s.n
def effect(ids, spid, kind, node, delay, dur):
    preset = {"fade": ('10','0','fade'), "wipe": ('22','8','wipe(left)')}[kind]
    return (f'<p:par><p:cTn id="{ids.nx()}" fill="hold"><p:stCondLst><p:cond delay="{delay}"/></p:stCondLst><p:childTnLst>'
      f'<p:par><p:cTn id="{ids.nx()}" presetID="{preset[0]}" presetClass="entr" presetSubtype="{preset[1]}" fill="hold" nodeType="{node}"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
      f'<p:set><p:cBhvr><p:cTn id="{ids.nx()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>'
      f'<p:animEffect transition="in" filter="{preset[2]}"><p:cBhvr><p:cTn id="{ids.nx()}" dur="{dur}"/><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:animEffect>'
      '</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
def timing(groups):
    # groups: list of clicks; each click is a list of (spid, kind, dur, gap_after)
    ids = Ids(); clicks = ""
    for steps in groups:
        inner = ""; t = 0; prev_with = False
        for i,(spid,kind,dur,gap) in enumerate(steps):
            node = "clickEffect" if i == 0 else ("withEffect" if prev_with else "afterEffect")
            inner += effect(ids, spid, kind, node, t, dur)
            prev_with = gap < 0
            if gap >= 0: t += dur + gap
        clicks += f'<p:par><p:cTn id="{ids.nx()}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>{inner}</p:childTnLst></p:cTn></p:par>'
    return ('<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
      '<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
      + clicks +
      '</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
      '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>'
      '</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>')
TRANS = '<p:transition spd="med"><p:fade/></p:transition>'
zout = zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED)
for it in zin.infolist():
    data = zin.read(it.filename)
    if re.fullmatch(r"ppt/slides/slide\d+\.xml", it.filename):
        x = data.decode("utf8"); extra = TRANS
        if 'name="anim_n8"' in x:
            extra += timing([[(sid(x, f"anim_n{n}"), "fade", 600, 900) for n in (8,16,32,64)]])
        if 'name="anim_ftc_area"' in x:
            extra += timing([[(sid(x,"anim_ftc_area"),"wipe",2500,300),(sid(x,"anim_ftc_mensaje"),"fade",600,0)]])
        if 'name="anim_panel_L"' in x:
            extra += timing([[(sid(x,"anim_panel_"+k),"fade",600,0),(sid(x,"anim_formula_"+k),"fade",600,0)] for k in "LUS"] + [[(sid(x,"anim_orden"),"fade",600,0)]])
        if 'name="anim_eps10"' in x:
            extra += timing([[(sid(x, f"anim_eps{n}"), "fade", 600, 1100) for n in (10,20,40)]])
        if 'name="anim_definicion"' in x:
            extra += timing([[(sid(x,"anim_banda"),"fade",500,0),(sid(x,"anim_definicion"),"fade",600,0)]])
        gen = re.findall(r'<p:cNvPr id="(\d+)" name="an_(\d+)_(\d+)_(fade|wipe)_(-?\d+)_\d+"', x)
        if gen:
            clicks = {}
            for spid,c,o,kind,gap in gen: clicks.setdefault(int(c), []).append((int(o), spid, kind, int(gap)))
            groups = []
            for c in sorted(clicks):
                groups.append([(spid, kind, 2000 if kind == "wipe" else 600, gap) for o,spid,kind,gap in sorted(clicks[c])])
            assert "<p:timing>" not in extra
            extra += timing(groups)
        assert x.rstrip().endswith("</p:sld>")
        x = x.rstrip()[:-len("</p:sld>")] + extra + "</p:sld>"; data = x.encode("utf8")
    zout.writestr(it, data)
zout.close()
