/* Only in the test copy: the character screen opens every time, and every player has a finished island, rank 40 and 10,000 credits, a tame grown pet, and starts outside between the buildings */
{
  const join = enter; enter = async function () {
    const isNew = !players[pick]?.name && !localSave(pick)?.name; await join(); if (!my) return;
    if (isNew) { my.credits = 10000; my.rk = 40; my.met = 0x7fffffff; my.q = 99; Quest.set(false); }
    if (!my.pet?.s) my.pet = Pet.read({ pet: { s: 1, n: 3, w: 100, g: 54000, h: 5400 } }).pet;
    'hall,market,work,yard,fish,butcher,bakery,garden,decor,mon'.split(',').forEach((t, i) => { if (!my.plots[i] && !Object.values(my.plots).some(p => p?.t == t)) my.plots[i] = { t, l: 3 }; }); my.plots[PORT] = my.plots[PORT] || { t: 'port', l: 3 }; refreshBase(me);
    aboard = false; const l = homeOf(me), [x, z] = toWorld(l, .1, 3.2); jump(x, z); pos.a = Math.PI; eyeBehind(); hud(); tell(); save(); if (!isNew) lookPanel(true);
  };
}
