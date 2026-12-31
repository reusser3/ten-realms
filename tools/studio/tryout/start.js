/* Only in the test copy: a new player starts with a Realm House, market and workshop, rank 40 and 10,000 credits, in the market */
{
  const join = enter; enter = async function () {
    const isNew = !players[pick]?.name && !localSave(pick)?.name; await join(); if (!isNew || !my) return;
    my.credits = 10000; my.rk = 40; my.met = 0x7fffffff; my.q = 99; Object.assign(my.plots, { 0: { t: 'hall', l: 3 }, 1: { t: 'market', l: 3 }, 2: { t: 'work', l: 2 } }); refreshBase(me); Quest.set(false);
    aboard = false; jump(roomX(me, 1), 2); if (inside(pos.x)) pos.z = roomNow.front - .9; pos.a = Math.PI; eyeBehind(); hud(); tell(); save();
  };
}
