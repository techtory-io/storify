/* Storify showcase kit.
 *
 * Builds presentation elements for store compositions in plain DOM/CSS so the
 * headless renderer can draw them with no external assets:
 *
 *   <div class="sk-device" data-screen="../screens/iphone/en/01-home.png"
 *        data-device="iphone" data-finish="natural" data-style="3d"
 *        (data-device: iphone, android, tablet, fold, duo-outer, duo-inner)
 *        style="width:640px; --sk-ry:-45deg; --sk-rx:8deg; --sk-rz:6deg"></div>
 *
 *   <div class="sk-float sk-float-far" data-screen="../screens/iphone/en/01-home.png"
 *        data-crop="4.5 19 91 21" style="left:80px; top:700px; width:420px; --sk-rot:-18deg"></div>
 *
 *   <div class="sk-laurel" data-title="App of the Day" data-sub="Apple · 2026"></div>
 *   <div class="sk-rating" data-value="4.8" data-count="12.4K ratings"></div>
 *
 * The device is a real 3D prism (front glass, extruded metal band with rounded
 * corners, buttons, back plate), so it can be turned to any angle. The screen
 * image is placed untouched; nothing is drawn over the app UI except the
 * hardware cutout and an optional faint glass reflection.
 *
 * See references/showcase-kit.md for every option.
 */
(function () {
  'use strict';

  // Proportions are fractions of the device body width.
  var DEVICES = {
    iphone: {
      radius: 0.158, rim: 0.011, bezel: 0.024, depth: 0.105, cutout: 'island',
      buttons: [
        { side: 'left', from: 0.165, to: 0.2 },
        { side: 'left', from: 0.235, to: 0.3 },
        { side: 'left', from: 0.32, to: 0.385 },
        { side: 'right', from: 0.265, to: 0.37 },
      ],
    },
    android: {
      radius: 0.118, rim: 0.009, bezel: 0.02, depth: 0.1, cutout: 'punch',
      buttons: [
        { side: 'right', from: 0.2, to: 0.31 },
        { side: 'right', from: 0.345, to: 0.4 },
      ],
    },
    tablet: {
      radius: 0.062, rim: 0.006, bezel: 0.03, depth: 0.03, cutout: 'none',
      buttons: [{ side: 'top', from: 0.84, to: 0.92 }],
    },
    // Opened Android foldable: a thin, wide slab with tight corners and a slim bezel.
    fold: {
      radius: 0.07, rim: 0.006, bezel: 0.016, depth: 0.028, cutout: 'none',
      buttons: [
        { side: 'right', from: 0.2, to: 0.28 },
        { side: 'right', from: 0.31, to: 0.36 },
      ],
    },
    // iPhone Duo closed, outer display (84.1 x 117.8 x 11.3 mm): a short
    // passport-shaped body. The hinge spine runs down the left edge with
    // near-square corners; the free edge on the right has large round corners.
    // Hole-punch camera in the top-right corner, volume buttons on the top
    // edge, Touch ID side button and Camera Control on the right edge.
    'duo-outer': {
      radius: 0.15, radii: [0.016, 0.15, 0.15, 0.016],   // tl, tr, br, bl
      rim: 0.008, bezel: 0.016, depth: 0.134, cutout: 'punch-corner',
      hinge: 'left', hingeWidth: 0.03, seam: true,
      buttons: [
        { side: 'top', from: 0.45, to: 0.55 },
        { side: 'top', from: 0.63, to: 0.73 },
        { side: 'right', from: 0.28, to: 0.42 },
        { side: 'right', from: 0.64, to: 0.78, flush: true },
      ],
    },
    // iPhone Duo opened, inner display (164.6 x 117.8 x 5.2 mm). Proportions
    // are fractions of the short side, so one spec serves both orientations:
    // a landscape screen gives the natural book pose (hinge vertical), a
    // portrait screen gives the device turned a quarter turn (hinge horizontal).
    // The camera is under the display, so there is no cutout.
    'duo-inner': {
      unit: 'short', radius: 0.107, rim: 0.007, bezel: 0.022, depth: 0.044, cutout: 'none',
      hinge: 'middle', hingeWidth: 0.05,
      buttons: [
        { side: 'top', from: 0.73, to: 0.78 },
        { side: 'top', from: 0.815, to: 0.865 },
        { side: 'right', from: 0.28, to: 0.42 },
        { side: 'right', from: 0.64, to: 0.78, flush: true },
      ],
      // The same hardware after a quarter turn counter-clockwise.
      buttonsPortrait: [
        { side: 'left', from: 0.135, to: 0.185 },
        { side: 'left', from: 0.22, to: 0.27 },
        { side: 'top', from: 0.28, to: 0.42 },
        { side: 'top', from: 0.64, to: 0.78, flush: true },
      ],
    },
  };

  // Metal finishes as [hue, saturation %, lightness %].
  var FINISHES = {
    natural: [36, 9, 62],
    black: [220, 5, 22],
    silver: [210, 6, 80],
    gold: [40, 30, 68],
    blue: [214, 22, 42],
    white: [40, 8, 88],
    'star-white': [42, 10, 85],
    'night-sky': [216, 30, 21],
  };

  function px(n) { return (Math.round(n * 100) / 100) + 'px'; }

  function el(cls, parent) {
    var node = document.createElement('div');
    node.className = cls;
    if (parent) parent.appendChild(node);
    return node;
  }

  function metal(finish, shift) {
    var l = Math.max(4, Math.min(97, finish[2] + shift));
    return 'hsl(' + finish[0] + ' ' + finish[1] + '% ' + l + '%)';
  }

  // Closed outline of a rounded rectangle, clockwise from the top-right arc.
  // radii is [top-left, top-right, bottom-right, bottom-left].
  function outline(w, h, radii, steps) {
    var pts = [];
    var corners = [
      [w - radii[1], radii[1], -90, radii[1]], [w - radii[2], h - radii[2], 0, radii[2]],
      [radii[3], h - radii[3], 90, radii[3]], [radii[0], radii[0], 180, radii[0]],
    ];
    corners.forEach(function (c) {
      for (var i = 0; i <= steps; i++) {
        var a = (c[2] + (90 * i) / steps) * Math.PI / 180;
        pts.push([c[0] + c[3] * Math.cos(a), c[1] + c[3] * Math.sin(a)]);
      }
    });
    return pts;
  }

  // Cut the straight edges that a centre hinge crosses, so the hinge cover can
  // be shaded as its own piece of the band. Returns [p0, p1, isHinge] segments.
  function segments(pts, w, h, hinge) {
    var out = [];
    for (var i = 0; i < pts.length; i++) {
      var a = pts[i], b = pts[(i + 1) % pts.length];
      var k = hinge ? hinge.axis : -1;           // 0: hinge is vertical, cuts top/bottom edges
      var o = 1 - k, lim = k === 0 ? h : w;
      var onEdge = hinge && Math.abs(a[o] - b[o]) < 0.01 && (a[o] < 0.01 || a[o] > lim - 0.01);
      if (!onEdge) { out.push([a, b, false]); continue; }
      var dir = b[k] > a[k] ? 1 : -1;
      var c0 = hinge.mid - dir * hinge.half, c1 = hinge.mid + dir * hinge.half;
      var m0 = a.slice(), m1 = a.slice();
      m0[k] = c0; m1[k] = c1;
      out.push([a, m0, false], [m0, m1, true], [m1, b, false]);
    }
    return out;
  }

  // A flat strip standing on the outline segment p0 -> p1 and running back in Z.
  function strip(parent, p0, p1, zTop, depth, background, overlap) {
    var dx = p1[0] - p0[0], dy = p1[1] - p0[1];
    var len = Math.hypot(dx, dy);
    var node = el('sk-strip', parent);
    node.style.width = px(len + (overlap || 0));
    node.style.height = px(depth);
    node.style.background = background;
    node.style.transform =
      'translate3d(' + px(p0[0]) + ',' + px(p0[1]) + ',' + px(zTop) + ') ' +
      'rotateZ(' + (Math.atan2(dy, dx) * 180 / Math.PI).toFixed(3) + 'deg) rotateX(-90deg)';
    return node;
  }

  function bandGradient(finish, light, seam) {
    // Across the thickness: bright chamfer, body, soft core shadow, bright chamfer.
    // seam: two stacked halves (a closed foldable) with a dark gap between them.
    if (seam) {
      return 'linear-gradient(180deg,' +
        metal(finish, light + 26) + ' 0%,' +
        metal(finish, light + 6) + ' 7%,' +
        metal(finish, light - 6) + ' 40%,' +
        metal(finish, light + 14) + ' 46.5%,' +
        'rgba(0,0,0,.9) 48%, rgba(0,0,0,.9) 52%,' +
        metal(finish, light + 14) + ' 53.5%,' +
        metal(finish, light - 8) + ' 62%,' +
        metal(finish, light + 1) + ' 92%,' +
        metal(finish, light + 20) + ' 100%)';
    }
    return 'linear-gradient(180deg,' +
      metal(finish, light + 26) + ' 0%,' +
      metal(finish, light + 7) + ' 8%,' +
      metal(finish, light - 2) + ' 34%,' +
      metal(finish, light - 10) + ' 58%,' +
      metal(finish, light + 1) + ' 91%,' +
      metal(finish, light + 20) + ' 100%)';
  }

  // The hinge cover is bead-blasted, not polished: an even, soft sheen.
  function hingeGradient(finish, light) {
    return 'linear-gradient(180deg,' +
      metal(finish, light + 3) + ' 0%,' +
      metal(finish, light - 4) + ' 50%,' +
      metal(finish, light + 2) + ' 100%)';
  }

  function buildDevice(host, aspect) {
    var spec = DEVICES[host.dataset.device] || DEVICES.iphone;
    var finish = FINISHES[host.dataset.finish] || FINISHES.natural;
    var style = host.dataset.style || '3d';
    var w = host.getBoundingClientRect().width || host.offsetWidth;
    // offsetWidth ignores transforms; prefer it when available.
    if (host.offsetWidth) w = host.offsetWidth;

    var frameless = style === 'none';
    var landscape = aspect < 1;
    // u: the length the spec's fractions multiply. Body width, or for specs
    // that work in both orientations the body's short side.
    var u = spec.unit === 'short' && landscape ? w * aspect : w;
    var rim = frameless ? 0 : spec.rim * u;
    var bezel = frameless ? 0 : spec.bezel * u;
    var inset = rim + bezel;
    var hingeW = !frameless && spec.hinge === 'left' ? spec.hingeWidth * u : 0;
    var insetL = inset + hingeW;
    var radii = (spec.radii || [spec.radius, spec.radius, spec.radius, spec.radius]).map(function (r) {
      return (frameless ? r * 0.62 : r) * u;
    });
    var screenW = w - insetL - inset;
    var screenH = screenW * aspect;
    var h = screenH + inset * 2;
    var depth = style === '3d' ? spec.depth * u : 0;
    var radiusCss = radii.map(px).join(' ');
    var buttons = (!landscape && spec.buttonsPortrait) || spec.buttons;

    // A centre hinge runs across the short dimension of the opened device.
    var midHinge = !frameless && spec.hinge === 'middle'
      ? { axis: landscape ? 0 : 1, mid: (landscape ? w : h) / 2, half: spec.hingeWidth * u / 2 }
      : null;

    host.style.height = px(h);
    host.classList.add('sk-ready', 'sk-style-' + style);

    var body = el('sk-body', host);

    // Soft contact shadow floating behind the device.
    if (host.dataset.shadow !== 'off') {
      var shadow = el('sk-shadow', body);
      var spread = u * 0.04;
      shadow.style.cssText +=
        'left:' + px(spread) + ';top:' + px(spread) + ';width:' + px(w - spread * 2) + ';height:' + px(h - spread * 2) + ';' +
        'border-radius:' + radiusCss + ';filter:blur(' + px(u * 0.075) + ');' +
        'transform:translate3d(' + px(u * 0.05) + ',' + px(u * 0.09) + ',' + px(-(depth + u * 0.22)) + ');';
    }

    if (depth) {
      var lightDir = [-0.55, -0.83];
      segments(outline(w, h, radii, 12), w, h, midHinge).forEach(function (seg) {
        var a = seg[0], b = seg[1];
        var dx = b[0] - a[0], dy = b[1] - a[1];
        var len = Math.hypot(dx, dy);
        if (len < 0.01) return;
        var facing = (dy / len) * lightDir[0] + (-dx / len) * lightDir[1];
        // The spine of a closed foldable is one hinge cover; its other edges
        // show the two halves stacked.
        var spine = spec.hinge === 'left' && dy / len < -0.97;
        var background = seg[2] || spine
          ? hingeGradient(finish, facing * 8 - 3)
          : bandGradient(finish, facing * 13, spec.seam);
        strip(body, a, b, 0, depth, background, 0.7);
      });

      // Hardware buttons: small plates standing just proud of the band.
      // On a closed foldable they sit on the rear half, clear of the seam.
      var bd = depth * (spec.seam ? 0.24 : 0.34);
      var z = spec.seam ? -(depth * 0.75 - bd / 2) : -(depth - bd) / 2;
      buttons.forEach(function (btn) {
        var proud = Math.max(1.5, u * 0.0045) * (btn.flush ? 0.35 : 1);
        var p0, p1;
        if (btn.side === 'left') { p0 = [-proud, h * btn.to]; p1 = [-proud, h * btn.from]; }
        else if (btn.side === 'right') { p0 = [w + proud, h * btn.from]; p1 = [w + proud, h * btn.to]; }
        else { p0 = [w * btn.from, -proud]; p1 = [w * btn.to, -proud]; }
        var plate = strip(body, p0, p1, z, bd, bandGradient(finish, btn.flush ? -6 : 8), 0);
        plate.style.borderRadius = px(bd / 2.2);
      });

      var back = el('sk-back', body);
      back.style.cssText += 'border-radius:' + radiusCss + ';background:' + metal(finish, -8) + ';transform:translateZ(' + px(-depth) + ');';
    }

    var face = el('sk-face', body);
    face.style.borderRadius = radiusCss;
    if (!frameless) {
      face.style.background = '#050506';
      face.style.boxShadow =
        'inset 0 0 0 ' + px(rim) + ' ' + metal(finish, 6) + ',' +
        'inset 0 0 0 ' + px(rim + Math.max(1, u * 0.002)) + ' rgba(0,0,0,.85),' +
        'inset ' + px(rim * 0.5) + ' ' + px(rim * 0.5) + ' ' + px(rim) + ' ' + metal(finish, 26);
    }

    // Closed foldable: the hinge cover is a matte strip beside the glass.
    if (hingeW) {
      var spineFace = el('sk-hinge', face);
      spineFace.style.cssText += 'left:0;top:0;width:' + px(hingeW + rim) + ';height:100%;' +
        'background:linear-gradient(90deg,' + metal(finish, 8) + ' 0%,' + metal(finish, -4) + ' 30%,' +
        metal(finish, -11) + ' 78%,' + metal(finish, 2) + ' 100%);' +
        'box-shadow:' + px(Math.max(1, u * 0.003)) + ' 0 0 rgba(0,0,0,.9);';
    }
    // Opened foldable: the ends of the hinge cover break the polished rim.
    if (midHinge && rim) {
      [0, 1].forEach(function (end) {
        var cap = el('sk-hinge', face);
        var along = px(midHinge.mid - midHinge.half), size = px(midHinge.half * 2), across = px(rim);
        cap.style.cssText += (landscape
          ? 'left:' + along + ';width:' + size + ';height:' + across + ';' + (end ? 'bottom:0;' : 'top:0;')
          : 'top:' + along + ';height:' + size + ';width:' + across + ';' + (end ? 'right:0;' : 'left:0;')) +
          'background:' + metal(finish, -7) + ';';
      });
    }

    var screenRadii = radii.map(function (r, i) {
      // Next to a spine the glass keeps a small corner of its own.
      var own = hingeW && (i === 0 || i === 3) ? u * 0.012 : 0;
      return Math.max(own, r - inset);
    });
    var screen = el('sk-screen', face);
    screen.style.cssText += 'left:' + px(insetL) + ';top:' + px(inset) + ';width:' + px(screenW) + ';height:' + px(screenH) + ';' +
      'border-radius:' + screenRadii.map(px).join(' ') + ';';
    var img = host.querySelector('img.sk-source');
    img.classList.remove('sk-source');
    img.classList.add('sk-shot');
    screen.appendChild(img);

    var cutout = host.dataset.cutout || (frameless ? 'none' : spec.cutout);
    if (cutout === 'island') {
      var island = el('sk-cutout', screen);
      var iw = screenW * 0.305, ih = screenW * 0.09;
      island.style.cssText += 'width:' + px(iw) + ';height:' + px(ih) + ';left:' + px((screenW - iw) / 2) + ';top:' + px(screenW * 0.028) + ';border-radius:' + px(ih / 2) + ';';
    } else if (cutout === 'punch') {
      var punch = el('sk-cutout', screen);
      var d = screenW * 0.058;
      punch.style.cssText += 'width:' + px(d) + ';height:' + px(d) + ';left:' + px((screenW - d) / 2) + ';top:' + px(screenW * 0.03) + ';border-radius:50%;';
    } else if (cutout === 'punch-corner') {
      // Hole-punch camera tucked into the top-right corner (iPhone Duo outer display).
      var lens = el('sk-cutout sk-lens', screen);
      var ld = screenW * 0.086, off = screenW * 0.06;
      lens.style.cssText += 'width:' + px(ld) + ';height:' + px(ld) + ';right:' + px(off) + ';top:' + px(off) + ';border-radius:50%;';
    }

    if (host.dataset.glare !== 'off' && !frameless) el('sk-glare', screen);

    // A barely-there crease where the inner display folds.
    if (midHinge && host.dataset.crease !== 'off') {
      var crease = el('sk-crease', screen);
      var cw = midHinge.half * 1.3;
      crease.style.cssText += (landscape
        ? 'top:0;height:100%;width:' + px(cw) + ';left:' + px((screenW - cw) / 2) + ';'
        : 'left:0;width:100%;height:' + px(cw) + ';top:' + px((screenH - cw) / 2) + ';') +
        'background:linear-gradient(' + (landscape ? '90deg' : '180deg') +
        ',rgba(0,0,0,0) 0%,rgba(0,0,0,.035) 40%,rgba(255,255,255,.03) 60%,rgba(255,255,255,0) 100%);';
    }
  }

  function initDevice(host) {
    if (host.dataset.skBuilt) return;
    host.dataset.skBuilt = '1';
    var img = document.createElement('img');
    img.className = 'sk-source';
    img.alt = host.dataset.alt || '';
    host.appendChild(img);
    var done = false;
    function build() {
      if (done) return;
      done = true;
      var aspect = img.naturalWidth ? img.naturalHeight / img.naturalWidth : 874 / 402;
      if (host.dataset.aspect) {
        var parts = host.dataset.aspect.split('/');
        aspect = parseFloat(parts[1]) / parseFloat(parts[0]);
      }
      buildDevice(host, aspect);
    }
    img.addEventListener('load', build);
    img.addEventListener('error', build);
    img.src = host.dataset.screen;
    if (img.complete && img.naturalWidth) build();
  }

  // ---- Floating app elements ---------------------------------------------
  // A piece of a rendered screen (a card, button, chip, icon) cropped out and
  // set adrift in the background. data-crop is "x y w h" in percent of the
  // screen image, so the pixels are always the app's own.

  function initFloat(host) {
    if (host.dataset.skBuilt) return;
    host.dataset.skBuilt = '1';
    var crop = (host.dataset.crop || '0 0 100 100').trim().split(/[\s,]+/).map(parseFloat);
    var img = document.createElement('img');
    img.className = 'sk-source';
    img.alt = '';
    host.appendChild(img);
    var done = false;
    function build() {
      if (done) return;
      done = true;
      if (!img.naturalWidth || crop.length !== 4 || crop.some(isNaN)) return;
      var w = host.offsetWidth;
      var scale = w / (img.naturalWidth * crop[2] / 100);
      host.style.height = px(img.naturalHeight * crop[3] / 100 * scale);
      host.style.backgroundImage = 'url("' + img.src + '")';
      host.style.backgroundSize = px(img.naturalWidth * scale) + ' ' + px(img.naturalHeight * scale);
      host.style.backgroundPosition = px(-img.naturalWidth * crop[0] / 100 * scale) + ' ' + px(-img.naturalHeight * crop[1] / 100 * scale);
      host.classList.add('sk-ready');
    }
    img.addEventListener('load', build);
    img.addEventListener('error', build);
    img.src = host.dataset.screen;
    if (img.complete && img.naturalWidth) build();
  }

  // ---- Laurel badge ------------------------------------------------------

  function laurelBranch() {
    var leaves = '';
    var cx = 62, cy = 58, r = 46, count = 9;
    for (var i = 0; i < count; i++) {
      var t = i / (count - 1);
      var a = (100 + t * 150) * Math.PI / 180;
      var x = cx + r * Math.cos(a), y = cy + r * Math.sin(a);
      var tangent = a * 180 / Math.PI + 90;
      var size = 25 - t * 9;
      [-34, 30].forEach(function (splay, k) {
        var len = size * (k ? 0.82 : 1), wid = len * 0.34;
        leaves += '<path transform="translate(' + x.toFixed(2) + ' ' + y.toFixed(2) + ') rotate(' + (tangent + splay).toFixed(1) + ')" d="M0 0 Q' +
          (len / 2).toFixed(2) + ' ' + (-wid).toFixed(2) + ' ' + len.toFixed(2) + ' 0 Q' + (len / 2).toFixed(2) + ' ' + wid.toFixed(2) + ' 0 0Z"/>';
      });
    }
    return '<svg class="sk-laurel-branch" viewBox="0 0 64 116" aria-hidden="true"><g fill="currentColor">' + leaves + '</g></svg>';
  }

  function escapeHtml(text) {
    return String(text).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }

  function initLaurel(host) {
    if (host.dataset.skBuilt) return;
    host.dataset.skBuilt = '1';
    var inner = host.innerHTML.trim();
    if (!inner) {
      inner = '';
      if (host.dataset.kicker) inner += '<span class="sk-laurel-kicker">' + escapeHtml(host.dataset.kicker) + '</span>';
      if (host.dataset.title) inner += '<span class="sk-laurel-title">' + escapeHtml(host.dataset.title) + '</span>';
      if (host.dataset.sub) inner += '<span class="sk-laurel-sub">' + escapeHtml(host.dataset.sub) + '</span>';
    }
    host.innerHTML = laurelBranch() + '<div class="sk-laurel-text">' + inner + '</div>' + laurelBranch();
  }

  // ---- Rating ------------------------------------------------------------

  var STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 1.8l3.09 6.46 7.1.93-5.2 4.94 1.33 7.03L12 17.72l-6.32 3.44 1.33-7.03-5.2-4.94 7.1-.93z"/></svg>';

  function initRating(host) {
    if (host.dataset.skBuilt) return;
    host.dataset.skBuilt = '1';
    var value = Math.max(0, Math.min(5, parseFloat(host.dataset.value)));
    if (isNaN(value)) { host.textContent = 'sk-rating needs data-value'; return; }
    var row = STAR + STAR + STAR + STAR + STAR;
    var html = '<span class="sk-rating-value">' + escapeHtml(host.dataset.value) + '</span>' +
      '<span class="sk-rating-stars"><span class="sk-rating-base">' + row + '</span>' +
      '<span class="sk-rating-fill" style="width:' + (value / 5 * 100).toFixed(2) + '%">' + row + '</span></span>';
    if (host.dataset.count) html += '<span class="sk-rating-count">' + escapeHtml(host.dataset.count) + '</span>';
    host.innerHTML = html;
  }

  function init() {
    Array.prototype.forEach.call(document.querySelectorAll('.sk-device'), initDevice);
    Array.prototype.forEach.call(document.querySelectorAll('.sk-float'), initFloat);
    Array.prototype.forEach.call(document.querySelectorAll('.sk-laurel'), initLaurel);
    Array.prototype.forEach.call(document.querySelectorAll('.sk-rating'), initRating);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
  window.StorifyKit = { init: init };
})();
