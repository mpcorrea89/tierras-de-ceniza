// ===== SIMULADOR DE MECÁNICAS - TIERRAS DE CENIZA =====
// Ejecuta con: node tools/simulate.js
// Simula partidas completas para testear mecánicas
// OJO: usa su propio parser y su propio combate, no el motor real (template.html).
// Sus cifras (p. ej. 9.5% de supervivencia) son orientativas hasta compararlas con tools/nodetest.

const fs = require('fs');
const path = require('path');

// Cargar reglas y libro
const ruleset = JSON.parse(fs.readFileSync('rulesets/ashlands.json', 'utf-8'));
const bookText = fs.readFileSync('books/cenizas.txt', 'utf-8');

// Parser simple del libro (versión JS del parser Python)
function parseBook(text) {
  const book = { title: 'Sin título', start: null, ruleset: null, nodes: {}, warnings: [] };
  let cur = null;
  
  const GOTO = /,?\s*\b(?:ve|pasa|vuelve|regresa)\s+(?:al|a)\s+(?:la\s+sección\s+)?(\d+)\s*\.?/i;
  const COND = /^Si\s+(no\s+)?(tienes|conoces|sabes)\s+(?:el\s+hechizo\s+|la\s+pista\s+|el\s+|la\s+|los\s+|las\s+|un\s+|una\s+)?([^,]+),\s*/i;
  
  function norm(s) {
    return String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/\s+/g, ' ').trim();
  }
  
  function kv(s) {
    const o = {};
    (s.match(/\b(win|lose|flee)=(\d+)/g) || []).forEach(x => {
      const p = x.split('=');
      o[p[0]] = +p[1];
    });
    const lm = s.match(/\bloot=(\d+)d(\d+)/i);
    if (lm) o.loot = { n: +lm[1], s: +lm[2] };
    const am = s.match(/\badv=([^|]+)/i);
    if (am) o.adv = norm(am[1]);
    return o;
  }
  
  function parseDirective(n, d) {
    const sp = d.indexOf(' ');
    const cmd = (sp < 0 ? d : d.slice(0, sp)).toLowerCase();
    const rest = sp < 0 ? '' : d.slice(sp + 1).trim();
    
    if (cmd === 'place') n.place = rest;
    else if (cmd === 'terrain') n.terrain = rest.toLowerCase();
    else if (cmd === 'repeat') n.repeat = true;
    else if (cmd === 'hp' || cmd === 'gold') n.effects.push({ type: cmd, n: parseInt(rest, 10) });
    else if (cmd === 'item') {
      const parts = rest.split('|').map(x => x.trim());
      const head = parts[0], ps = parts.slice(1);
      const i = head.indexOf(' ');
      const type = head.slice(0, i), name = head.slice(i + 1).trim();
      const it = { type, name };
      if (type === 'weapon') { it.skill = norm(ps[0] || ''); it.dmg = (ps[1] !== undefined && ps[1] !== '') ? parseInt(ps[1], 10) : 2; it.atk = 0; }
      if (type === 'armor') { it.def = (ps[0] !== undefined && ps[0] !== '') ? parseInt(ps[0], 10) : 1; }
      if (type === 'special') { it.desc = ps[0] || ''; }
      if (type === 'potion') { it.cure = (ps[0] || '').toLowerCase(); it.heal = ps[1] ? parseInt(ps[1], 10) : 0; }
      n.effects.push({ type: 'item', item: it });
    } else if (cmd === 'combat') {
      const p = rest.split('|').map(x => x.trim());
      n.combat = Object.assign({ name: p[0], skill: +p[1], hp: +p[2], dmg: /^\d+$/.test(p[3] || '') ? +p[3] : 0 }, kv(rest));
    } else if (cmd === 'test') {
      const m = rest.match(/^(\S+)\s+(\d+)/);
      n.test = Object.assign({ stat: norm(m[1]), target: +m[2] }, kv(rest));
    } else if (cmd === 'eat') n.effects.push({ type: 'eat' });
    else if (cmd === 'hazard') {
      const p = rest.split('|').map(x => x.trim());
      const m = p[0].match(/^(\S+)\s+(\d+)/);
      if (!m) return;
      const h = { type: 'hazard', stat: norm(m[1]), target: +m[2], dmg: 1 };
      p.slice(1).forEach(s => { const i = s.indexOf('='); if (i > 0) h[s.slice(0, i).trim()] = s.slice(i + 1).trim(); });
      h.dmg = parseInt(h.dmg, 10) || 0;
      h.poison = h.poison === '1';
      n.effects.push(h);
    } else if (cmd === 'safe') n.safe = true;
    else if (cmd === 'station') n.station = rest.toLowerCase();
    else if (cmd === 'clue') {
      const i = rest.indexOf('|');
      n.effects.push({ type: 'clue', id: norm(i < 0 ? rest : rest.slice(0, i)), text: i < 0 ? '' : rest.slice(i + 1).trim() });
    } else if (cmd === 'take') n.effects.push({ type: 'take', name: rest });
    else if (cmd === 'npc') n.npc = rest;
    else if (cmd === 'learn') n.effects.push({ type: 'learn', name: rest });
    else if (cmd === 'corpse') {
      const m = rest.match(/(\d+)d(\d+)/i);
      n.corpse = { n: m ? +m[1] : 1, s: m ? +m[2] : 6 };
    } else if (cmd === 'mood') n.mood = rest.trim().toLowerCase();
    else if (cmd === 'end') n.end = rest.toLowerCase().startsWith('win') ? 'win' : 'dead';
  }
  
  for (const raw of text.replace(/\r/g, '').split('\n')) {
    const line = raw.trim();
    let m;
    if (!cur && (m = line.match(/^#\s+(.+)$/))) { book.title = m[1]; continue; }
    if ((m = line.match(/^§\s*(\d+)\s*$/))) {
      cur = { id: +m[1], place: '', text: [], choices: [], effects: [], repeat: false, combat: null, test: null, end: null };
      if (cur.id in book.nodes) book.warnings.push('Sección duplicada ' + cur.id);
      book.nodes[cur.id] = cur;
      if (book.start === null) book.start = cur.id;
      continue;
    }
    if ((m = line.match(/^@ruleset\s+(\S+)/i)) && cur === null) { book.ruleset = m[1]; continue; }
    if (!cur || line === '') continue;
    if (line[0] === '@') { parseDirective(cur, line.slice(1).trim()); continue; }
    const g = line.match(GOTO);
    if (g) {
      let label = line.replace(GOTO, '').trim();
      let pay = 0;
      const pm = label.match(/\{pay:(\d+)\}/i);
      if (pm) { pay = +pm[1]; label = label.replace(pm[0], '').replace(/\s+/g, ' ').trim(); }
      const req = [];
      const cm = label.match(COND);
      if (cm) {
        const r = { item: norm(cm[3]), raw: cm[3].trim(), not: !!cm[1] };
        const kw = cm[2].toLowerCase();
        if (kw === 'conoces') r.spell = true;
        if (kw === 'sabes') r.clue = true;
        req.push(r);
        label = label.slice(cm[0].length);
      }
      label = label.replace(/[\s,.;]+$/, '');
      label = label.charAt(0).toUpperCase() + label.slice(1);
      if (!label) label = 'Continuar';
      cur.choices.push({ to: +g[1], label, pay, req });
      continue;
    }
    if (cur) cur.text.push(line);
  }
  
  return book;
}

const book = parseBook(bookText);

// ===== MOTOR DE SIMULACIÓN =====

function createGameState() {
  const creation = ruleset.creation || { mode: 'pointbuy', base: 1, pool: 14, max: 8 };
  
  // Distribuir puntos de forma equilibrada
  const stats = {};
  const statIds = ruleset.stats.map(s => s.id);
  let pool = creation.pool;
  statIds.forEach(id => stats[id] = creation.base);
  
  // Distribuir puntos aleatoriamente
  while (pool > 0) {
    const id = statIds[Math.floor(Math.random() * statIds.length)];
    if (stats[id] < creation.max) {
      stats[id]++;
      pool--;
    }
  }
  
  const maxHp = ruleset.hp.base + ruleset.hp.perStat * stats[ruleset.hp.stat];
  
  return {
    stats,
    hp: maxHp,
    maxHp,
    gold: ruleset.startGold || 10,
    inv: [],
    spells: [],
    clues: {},
    applied: new Set(),
    node: book.start,
    msgs: [],
    combat: null,
    testRes: null,
    ended: null,
    healN: 0,
    day: 0,
    phase: 0,
    nights: 0,
    met: new Set(),
    aff: {},
    evDone: new Set(),
    dayUse: {},
    zone: null,
    travel: { food: 0, fatigue: 0, mount: null, mountSpeed: 1, fatigueMult: 1 },
    decisionHistory: [],
    undoStack: []
  };
}

function hpFor(stats) {
  return ruleset.hp.base + ruleset.hp.perStat * stats[ruleset.hp.stat];
}

function stv(stat) {
  return G.stats[stat] || 0;
}

// Simular combate simple
function simulateCombat(enemyName, playerStats) {
  const enemy = ruleset.enemies[enemyName];
  if (!enemy) return { win: false, hpLost: 0, rounds: 0 };
  
  let playerHp = hpFor(playerStats);
  let enemyHp = enemy.hp;
  let rounds = 0;
  
  const playerSkill = playerStats.destreza || 4;
  const enemySkill = enemy.sk;
  const playerDmg = Math.floor((playerStats.fuerza || 4) / ruleset.combat.dmgDiv);
  
  while (playerHp > 0 && enemyHp > 0 && rounds < 50) {
    rounds++;
    // Tirada jugador vs enemigo (2d6 + skill)
    const playerRoll = Math.floor(Math.random() * 6) + 1 + Math.floor(Math.random() * 6) + 1 + playerSkill;
    const enemyRoll = Math.floor(Math.random() * 6) + 1 + Math.floor(Math.random() * 6) + 1 + enemySkill;
    
    if (playerRoll >= enemyRoll) {
      // Jugador gana la ronda
      const dmg = playerDmg + Math.floor((playerStats.fuerza || 4) / 3);
      enemyHp -= dmg;
    } else {
      // Enemigo gana la ronda
      const dmg = enemy.dmg;
      playerHp -= dmg;
    }
  }
  
  return {
    win: playerHp > 0,
    hpLost: hpFor(G.stats) - playerHp,
    rounds,
    finalHp: playerHp
  };
}

// Aplicar efectos de una sección
function applyEffects(effects) {
  effects.forEach(eff => {
    if (eff.type === 'hp') G.hp = Math.min(G.maxHp, G.hp + eff.n);
    else if (eff.type === 'gold') G.gold += eff.n;
    else if (eff.type === 'item') {
      G.inv.push({ ...eff.item, qty: eff.item.qty || 1 });
    } else if (eff.type === 'clue') G.clues[eff.id] = eff.text;
    else if (eff.type === 'learn') G.spells.push(eff.name);
    else if (eff.type === 'take') {
      const idx = G.inv.findIndex(i => i.name === eff.name);
      if (idx >= 0) G.inv.splice(idx, 1);
    } else if (eff.type === 'hp') {
      G.hp = Math.max(0, G.hp + eff.n);
    }
  });
}

// Encontrar nodo por lugar
function locOf(nodeId) {
  const n = book.nodes[nodeId];
  return n && n.place ? n.place : '§' + nodeId;
}

// Encontrar ruta entre ubicaciones (BFS)
function findPath(fromLoc, toLoc) {
  const start = fromLoc, goal = toLoc;
  const adj = new Map();
  
  // Construir grafo de ubicaciones
  Object.values(book.nodes).forEach(n => {
    n.choices.forEach(c => {
      const a = locOf(G.node), b = locOf(c.to);
      if (a !== b && book.nodes[c.to]) {
        if (!adj.has(a)) adj.set(a, new Set());
        if (!adj.has(b)) adj.set(b, new Set());
        adj.get(a).add(b);
        adj.get(b).add(a);
      }
    });
  });
  
  const queue = [[start]];
  const visited = new Set([start]);
  
  while (queue.length) {
    const path = queue.shift();
    const current = path[path.length - 1];
    if (current === goal) return path;
    const neighbors = adj.get(current) || new Set();
    for (const n of neighbors) {
      if (!visited.has(n)) {
        visited.add(n);
        queue.push([...path, n]);
      }
    }
  }
  return null;
}

// Consumir comida
function consumeFood(n) {
  if (n <= 0) return true;
  const foodItems = G.inv.filter(i => i.type === 'food').sort((a, b) => (a.qty || 1) - (b.qty || 1));
  let need = n;
  for (const item of foodItems) {
    const take = Math.min(item.qty || 1, need);
    item.qty -= take;
    need -= take;
    if (item.qty <= 0) G.inv = G.inv.filter(i => i !== item);
    if (need <= 0) break;
  }
  if (need > 0) {
    G.inv = G.inv.filter(i => i.type !== 'food');
    return false;
  }
  return true;
}

// Añadir fatiga
function addFatigue(n) {
  if (!G.travel) G.travel = {};
  G.travel.fatigue = (G.travel.fatigue || 0) + n;
  const maxF = 100;
  if (G.travel.fatigue > maxF) G.travel.fatigue = maxF;
}

// Avanzar tiempo
function advanceTime(hours) {
  for (let i = 0; i < hours; i++) {
    const phase = G.phase || 0;
    if (phase === 2) {
      G.phase = 0; G.day = (G.day || 0) + 1; G.nights = (G.nights || 0) + 1; G.dayUse = {};
    } else {
      G.phase = phase + 1;
    }
  }
}

// Contar comida
function countFood() {
  return G.inv.filter(i => i.type === 'food').reduce((s, i) => s + (i.qty || 1), 0);
}

// Obtener penalización por fatiga
function getFatiguePenalty() {
  if (!G.travel) return 0;
  const f = G.travel.fatigue || 0;
  return Math.floor(f / 25);
}

// Simular una partida completa
function simulateGame(seed, maxSteps = 500) {
  Math.seedrandom(seed);
  
  G = createGameState();
  
  let steps = 0;
  let currentNode = book.start;
  const visited = new Set();
  const path = [];
  const combats = [];
  const clues = [];
  let totalGold = 0;
  let maxHpLost = 0;
  
  while (steps < maxSteps && G.hp > 0 && !G.ended) {
    steps++;
    visited.add(currentNode);
    path.push(currentNode);
    
    const node = book.nodes[currentNode];
    if (!node) break;
    
    // Aplicar efectos de entrada
    if (node.effects) applyEffects(node.effects);
    
    // Registrar pistas
    if (node.effects) {
      node.effects.forEach(eff => {
        if (eff.type === 'clue' && !clues.includes(eff.id)) clues.push(eff.id);
      });
    }
    
    // Combate
    if (node.combat && !G.combat) {
      const result = simulateCombat(node.combat.name, G.stats);
      combats.push({ enemy: node.combat.name, ...result });
      if (!result.win) {
        G.hp = 0;
        G.ended = 'dead';
        break;
      }
      G.hp = result.finalHp;
      maxHpLost = Math.max(maxHpLost, G.maxHp - G.hp);
    }
    
    // Prueba
    if (node.test && !G.testRes) {
      const stat = G.stats[node.test.stat] || 4;
      const target = node.test.target;
      const roll = Math.floor(Math.random() * 6) + 1 + Math.floor(Math.random() * 6) + 1 + stat;
      const passed = roll >= node.test.target;
      // Aplicar win/lose
      const next = passed ? node.test.win : node.test.lose;
      if (next) currentNode = next;
      else break;
      continue;
    }
    
    // Hazard
    const hazard = node.effects?.find(e => e.type === 'hazard');
    if (hazard) {
      const stat = G.stats[hazard.stat] || 4;
      const roll = Math.floor(Math.random() * 6) + 1 + Math.floor(Math.random() * 6) + 1 + stat;
      if (roll < hazard.target) {
        G.hp = Math.max(0, G.hp - hazard.dmg);
        if (hazard.poison) G.poison = 1;
      }
    }
    
    // Elegir siguiente opción (aleatoria entre disponibles)
    const availableChoices = node.choices.filter(c => {
      if (c.pay && G.gold < c.pay) return false;
      if (c.req) {
        return c.req.every(req => {
          if (req.not) return !G.clues[req.item] && !G.inv.some(i => i.name === req.item);
          return G.clues[req.item] || G.inv.some(i => i.name === req.item);
        });
      }
      return true;
    });
    
    if (availableChoices.length === 0) {
      // Sin opciones válidas, terminar
      break;
    }
    
    // Elegir aleatoriamente
    const choice = availableChoices[Math.floor(Math.random() * availableChoices.length)];
    
    // Pagar costo
    if (choice.pay) G.gold -= choice.pay;
    
    // Mover a siguiente nodo
    currentNode = choice.to;
  }
  
  return {
    seed,
    steps,
    survived: G.hp > 0,
    ended: G.ended,
    finalNode: currentNode,
    finalHp: G.hp,
    maxHp: G.maxHp,
    gold: G.gold,
    cluesFound: clues.length,
    combats,
    path: path.slice(0, 20), // primeros 20 pasos
    visitedZones: [...new Set(path.map(locOf))]
  };
}

// Ejecutar múltiples simulaciones
function runSimulations(count = 100) {
  console.log(`\n=== SIMULANDO ${count} PARTIDAS ===\n`);
  
  const results = [];
  for (let i = 0; i < count; i++) {
    const seed = `sim-${Date.now()}-${i}`;
    const result = simulateGame(seed, 1000);
    results.push(result);
    
    if ((i + 1) % 20 === 0) {
      console.log(`  ${i + 1}/${count}...`);
    }
  }
  
  // Estadísticas
  const survived = results.filter(r => r.survived).length;
  const dead = results.filter(r => !r.survived).length;
  const avgSteps = results.reduce((s, r) => s + r.steps, 0) / count;
  const avgGold = results.reduce((s, r) => s + r.gold, 0) / count;
  const avgClues = results.reduce((s, r) => s + r.cluesFound, 0) / count;
  const avgCombats = results.reduce((s, r) => s + r.combats.length, 0) / count;
  
  console.log('\n=== RESULTADOS ===');
  console.log(`Supervivientes: ${survived}/${count} (${(survived/count*100).toFixed(1)}%)`);
  console.log(`Muertos: ${dead}/${count} (${(dead/count*100).toFixed(1)}%)`);
  console.log(`Pasos promedio: ${avgSteps.toFixed(1)}`);
  console.log(`Oro promedio: ${avgGold.toFixed(1)}`);
  console.log(`Pistas promedio: ${avgClues.toFixed(1)}`);
  console.log(`Combates promedio: ${avgCombats.toFixed(1)}`);
  
  // Análisis de muertes por enemigo
  const deathByEnemy = {};
  results.filter(r => !r.survived).forEach(r => {
    const lastCombat = r.combats[r.combats.length - 1];
    if (lastCombat) {
      deathByEnemy[lastCombat.enemy] = (deathByEnemy[lastCombat.enemy] || 0) + 1;
    }
  });
  
  console.log('\nMuertes por enemigo:');
  Object.entries(deathByEnemy).sort((a, b) => b[1] - a[1]).forEach(([enemy, count]) => {
    console.log(`  ${enemy}: ${count}`);
  });
  
  // Zonas visitadas
  const zoneFreq = {};
  results.forEach(r => {
    r.visitedZones.forEach(z => zoneFreq[z] = (zoneFreq[z] || 0) + 1);
  });
  
  console.log('\nZonas visitadas (frecuencia):');
  Object.entries(zoneFreq).sort((a, b) => b[1] - a[1]).forEach(([zone, count]) => {
    console.log(`  ${zone}: ${count}/${count} (${(count/count*100).toFixed(0)}%)`);
  });
  
  return results;
}

// Seedrandom simple
Math.seedrandom = function(seed) {
  let h = 0;
  for (let i = 0; i < seed.length; i++) {
    h = Math.imul(31, h) + seed.charCodeAt(i) | 0;
  }
  Math.random = function() {
    h = Math.imul(1664525, h) + 1013904223;
    return (h >>> 0) / 4294967296;
  };
};

// Ejecutar si es el main
if (require.main === module) {
  console.log('🎮 SIMULADOR TIERRAS DE CENIZA');
  console.log('===============================');
  
  const results = runSimulations(200);
  
  console.log('\n=== SIMULACIÓN COMPLETA ===');
}

module.exports = { simulateGame, runSimulations, book, ruleset };