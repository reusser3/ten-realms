"""The snakes once more, stretched out from head to tail, for games in which they slither. Everything else is as in their own recipe"""
import kit,rigs
def stretched(id):
    realm,size,x,g=kit.ALL[id]
    def f():
        rigs.LONG.append(1)
        try:m=g();m.id=id+'_long';return m
        finally:rigs.LONG.clear()
    kit.ALL[id+'_long']=(realm,size,{**x,'long':1},f)
for i in ('vineviper','clouddragon','electriceel'):stretched(i)
