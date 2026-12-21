// Virtual file system for the hosted (Claude artifact) build of Machino Range.
// The ~800 MB of game assets ship as a few uncompressed ZIP archives (stored as artifact assets) plus vfs_index.json:
//   { gz: [names stored gzipped], packs: [byteSize...], urls: [packUrl...], files: { "path/name.ext": [[pack, offset, length], ...] } }  (offset = member data start)
// This shim answers the game's fetch() and <img src> requests for those paths from the packs.
// It asks for just the bytes it needs (HTTP Range); if the host ignores Range it downloads a whole pack once and keeps it.
(() => {
  const F = window.fetch.bind(window);
  const base = new URL('.', location.href).pathname;
  const TYPES = { glb: 'model/gltf-binary', webp: 'image/webp', png: 'image/png', jpg: 'image/jpeg', json: 'application/json', wav: 'audio/wav', mp3: 'audio/mpeg', ogg: 'audio/ogg' };
  let IDX = null, GZ = null;
  const idxP = F('vfs_index.json', { cache: 'no-cache' }).then((r) => r.json()).then((j) => (IDX = j));
  let ranged = null;                       // null = unknown, true = host honours Range, false = whole packs
  const whole = {}, used = new Set();
  const wholePack = (i) => whole[i] || (whole[i] = idxP.then(() => F(IDX.urls[i])).then((r) => { if (!r.ok) throw new Error('pack' + i + ' ' + r.status); return r.arrayBuffer(); }));
  // second visit: pieces already downloaded come from the browser's own storage (where the host allows it), keyed by pack url so a new pack never serves old data
  let CA = null; const caP = (async () => { try { CA = await caches.open('machino-range-1'); } catch (e) { CA = null; } })();
  async function seg(i, off, len) {
    await Promise.all([idxP, caP]); const key = location.origin + '/__mr' + IDX.urls[i] + '/' + off + '-' + len;
    if (CA) { try { const hit = await CA.match(key); if (hit) return await hit.arrayBuffer(); } catch (e) { CA = null; } }
    const ab = await net(i, off, len);
    if (CA) CA.put(key, new Response(ab)).catch(() => { CA = null; });      // storage full or blocked: carry on without it
    return ab;
  }
  async function net(i, off, len) {
    if (ranged !== false) {
      try {
        await idxP; const r = await F(IDX.urls[i], { headers: { Range: 'bytes=' + off + '-' + (off + len - 1) } });
        if (r.status === 206) { ranged = true; return await r.arrayBuffer(); }
        ranged = false;
        if (r.ok && !whole[i]) whole[i] = r.arrayBuffer();     // already downloading the whole pack: keep it
      } catch (e) { ranged = false; }
    }
    const ab = await wholePack(i);
    used.delete(i); used.add(i); if (used.size > 4) { const o = used.values().next().value; used.delete(o); delete whole[o]; }   // keep only the last few 29 MB packs in memory
    return new Uint8Array(ab, off, len);
  }
  const keyOf = (u) => {
    try {
      const x = new URL(u, location.href);
      if (x.origin !== location.origin || !x.pathname.startsWith(base)) return null;
      return decodeURIComponent(x.pathname.slice(base.length));
    } catch (e) { return null; }
  };
  async function blobOf(k) {
    await idxP;
    const e = IDX.files[k]; if (!e) return null;
    const parts = await Promise.all(e.map(([i, off, len]) => seg(i, off, len))), type = TYPES[k.split('.').pop().toLowerCase()] || 'application/octet-stream';
    GZ = GZ || new Set(IDX.gz || []);
    if (!GZ.has(k)) return new Blob(parts, { type });
    const raw = await new Response(new Blob(parts).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();   // models + sounds are stored gzipped (lossless)
    return new Blob([raw], { type });
  }
  window.fetch = async (u, o) => {
    const s = typeof u === 'string' ? u : u instanceof URL ? u.href : u && u.url;
    const k = s && keyOf(s);
    if (k && k !== 'vfs_index.json') {
      const b = await blobOf(k);
      if (b) return new Response(b, { status: 200, headers: { 'Content-Type': b.type, 'Content-Length': String(b.size) } });
    }
    return F(u, o);
  };
  const d = Object.getOwnPropertyDescriptor(HTMLImageElement.prototype, 'src');
  Object.defineProperty(HTMLImageElement.prototype, 'src', {
    configurable: true, enumerable: d.enumerable,
    get() { return d.get.call(this); },
    set(v) {
      const k = typeof v === 'string' && !v.startsWith('blob:') && !v.startsWith('data:') && keyOf(v);
      if (!k) { d.set.call(this, v); return; }
      blobOf(k).then((b) => { if (!b) { d.set.call(this, v); return; } const o = URL.createObjectURL(b), free = () => URL.revokeObjectURL(o); this.addEventListener('load', free, { once: true }); this.addEventListener('error', free, { once: true }); d.set.call(this, o); }, () => d.set.call(this, v));
    },
  });
  window.__vfs = { idx: () => IDX, ranged: () => ranged };
})();
