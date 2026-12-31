"""Numbers for the drawings of the people of the kingdom story: folds, painted beards, faces and mouths. art_murid.py and mulut.py add them to their own tables.
There is no sheet: 1 unit = 1 body unit (u = 1). Folds and beards are taken over from the students and moved to the new bodies."""
def buat(O):
    KEP = dict(pemuda=(1.06, 1.10, 17, 103), raja=(1.22, 1.16, 15, 97), pembesar=(1.24, 1.14, 17, 101), pertapa=(1.06, 1.18, 10, 94), tentara=(1.10, 1.14, 12, 95))          # the same as KEP in the file of each person
    I, L = 'ink', 'fill'; w1, w2 = (.1, 1.0, .6), (.1, 1.0, .8)
    def lipat(o, pilih, sx=1., dy=0., tengah=0, sampai=None):
        """folds of student o in body units; sx = wider or narrower"""
        B = O[o]; a = B['cx'][tengah]; m = (707, 1020)[tengah]; r = []
        for q in pilih: P = [(m+(x-a)/B['u']*sx, 962-(962-y)/B['u']+dy) for x, y in q[1]]; P = [(x, min(y, sampai)) for x, y in P] if sampai else P; r.append((q[0], tuple(P), *q[2:]))
        return tuple(r)
    def rambut(o, n, kunci):
        """painted beard of student o on the head of n"""
        B = O[o]; q = B[kunci]
        if not q: return None
        kx, ky, od, e = B['kep']; KX, KY, OD, E = KEP[n]; u = B['u']; yh = lambda p: 101+(975-(962-p)/u-e)/ky
        return [(((x-B['cx'][1])/u-od)/kx*KX+OD+1020, E+(yh(y)-101)*KY-13) if kunci.endswith('_s') else (x/(u*kx)*KX, E+(yh(y)-101)*KY-13) for x, y in q]
    jg = lambda o, n: {k: rambut(o, n, k) for k in ('jenggot', 'kumis', 'jenggot_s', 'kumis_s')}; dasar = dict(u=1., cx=(707, 1020, 1341), terbuka=0, tunik=()); d1, d2, d3 = (O['murid_%d' % i]['depan'] for i in (1, 2, 3))
    l3 = lipat('murid_3', d3[:3]+d3[4:7]); l3 = l3[:3]+((I, ((604, 372), (598, 410), (586, 440)), w1),)+l3[3:]+((I, ((810, 372), (816, 410), (828, 440)), w1),)            # sleeves of the youth: no rolled cuffs
    R = {
     'pemuda': dict(dasar, penuh=1, depan=l3+lipat('murid_3', d3[8:12])+lipat('murid_3', d3[12:]), samping=lipat('murid_3', O['murid_3']['samping'], tengah=1), jenggot=None, kumis=None, jenggot_s=None, kumis_s=None,
      mata=(28.4, 10.6, 94.0, 106.2), iris=(18.9, 100.8, 4.3, 5.2), alis=[(8.4, 87.2), (9.8, 83.6), (18, 81.6), (26.5, 82.6), (34, 89.2)], alis2=[(34, 89.2), (26, 86.6), (17.5, 86.0), (8.4, 88.4)], warna_alis=(60, 48, 44), kelopak=(90.8, .5), kantung=(111, .3), hidung=[(4.6, 119.0), (5.0, 121.2), (3.6, 122.4), (1.6, 122.2)], punggung=None, mulut=(11.4, 134.2, 136.4), bibir=142, kuping=(6.4, 116.8)),
     'raja': dict(dasar, penuh=1, depan=lipat('murid_1', d1[:8], 1.12, 6)+((I, ((640, 440), (628, 640), (616, 884)), w2), (L, ((638, 470), (612, 660), (586, 884), (616, 884), (626, 650))), (I, ((775, 440), (788, 640), (802, 884)), w2), (L, ((777, 470), (806, 660), (834, 884), (802, 884), (790, 650))))+((I, ((690, 440), (686, 640), (684, 880)), (.8, .7, .5)), (I, ((734, 440), (740, 620), (744, 880)), (.8, .7, .5))),
      samping=(), **jg('murid_1', 'raja'), mata=(27.6, 9.6, 96.2, 103.2), iris=(17.6, 99.6, 3.5, 3.9), alis=[(4.8, 93.8), (6.6, 87.6), (15, 85.4), (25, 84.6), (35.4, 90.6)], alis2=[(35.4, 90.6), (26, 90.0), (16, 92.0), (4.8, 95.8)], warna_alis=(54, 42, 40), kelopak=(93.4, .6), kantung=(106.6, .7), hidung=[(8.0, 119.2), (7.6, 122.2), (5.0, 124.0), (2.2, 124.0)], punggung=[(2.0, 101), (3.0, 110), (3.2, 118)], mulut=(9.8, 136.9, 136.8), bibir=0, kuping=(5, 116)),
     'pembesar': dict(dasar, depan=lipat('murid_2', d2[:3]+(d2[4],)*1+d2[4:7]+(d2[6],)+d2[8:10], 1., 8)+lipat('murid_2', d2[10:13])+lipat('murid_2', d2[14:16], 1., 8), samping=lipat('murid_2', O['murid_2']['samping'], tengah=1), **jg('murid_2', 'pembesar'),
      mata=(26.0, 10.4, 94.8, 105.2), iris=(17.0, 100.1, 3.9, 4.9), warna_iris=(112, 74, 46), alis=[(7.2, 88.4), (8.6, 84.8), (16, 82.2), (24, 83.4), (33, 91.6)], alis2=[(33, 91.6), (24, 87.4), (16, 86.4), (7.2, 89.6)], warna_alis=(112, 90, 76), kelopak=(91.6, .5), kantung=(108.6, .5), hidung=[(7.8, 116.2), (8.2, 119.4), (6.4, 121.6), (2.8, 121.2)], punggung=None, mulut=(13.4, 127.4, 130.2), bibir=136, kuping=(5.9, 116)),
     'pertapa': dict(dasar, penuh=1, depan=lipat('murid_1', d1[:8], .95, 8)+lipat('murid_1', d1[8:12], .90, 20), samping=lipat('murid_1', O['murid_1']['samping'], .95, 20, 1), **jg('murid_1', 'pertapa'),
      mata=(27.6, 10.2, 96.6, 104.8), iris=(18.6, 100.8, 3.8, 4.1), warna_iris=(84, 64, 52), alis=[(7.6, 91.0), (9.0, 87.8), (16.5, 86.2), (25, 88.6), (33.4, 97.0)], alis2=[(33.4, 97.0), (24, 92.6), (16, 90.6), (7.6, 92.4)], warna_alis=(240, 226, 210), kelopak=(93.2, .7), kantung=(108.0, .8), hidung=[(7.0, 120.6), (5.8, 123.2), (2.4, 124.0)], punggung=[(1.6, 102), (2.4, 111), (2.7, 118)], mulut=(9.0, 136.3, 137.2), bibir=0, kuping=(5, 116.5)),
     'tentara': dict(dasar, penuh=1, depan=lipat('murid_1', d1[:8], 1.06, 4)+((I, ((640, 588), (636, 640), (630, 676)), w2), (I, ((774, 588), (778, 640), (784, 676)), w2), (I, ((688, 590), (686, 640), (684, 676)), (.6, .7, .7)), (I, ((730, 590), (732, 640), (735, 676)), (.6, .7, .7))), samping=(), **jg('murid_2', 'tentara'),
      mata=(27.4, 10.2, 95.8, 103.8), iris=(17.8, 99.8, 3.8, 4.2), alis=[(6.0, 91.0), (7.6, 86.4), (16, 84.4), (25, 84.8), (34, 91.4)], alis2=[(34, 91.4), (25, 88.8), (16, 89.4), (6.0, 92.6)], warna_alis=(58, 45, 41), kelopak=(92.8, .5), kantung=(107.0, .5), hidung=[(7.4, 118.4), (7.0, 121.4), (5.0, 123.2), (2.2, 123.0)], punggung=[(1.8, 102), (2.6, 111), (2.8, 117)], mulut=(11.6, 134.0, 134.4), bibir=140, kuping=(5, 116.5))}
    for n in R: R[n]['kep'] = KEP[n]
    return R
m_ = dict(bibir=None, bawah=None, tinta=(88, 50, 42), lipat=False)
MULUT = {'pemuda': dict(m_, d='art-pemuda', b=10.8, c=134.4, m=136.4, buka=.95, pena=.85), 'raja': dict(m_, d='art-raja', b=9.4, c=136.6, m=136.9, buka=.74, pena=.8), 'pembesar': dict(m_, d='art-pembesar', b=12.0, c=128.0, m=130.2, buka=.95, pena=.85), 'pertapa': dict(m_, d='art-pertapa', b=8.4, c=136.3, m=137.2, buka=.66, pena=.7), 'tentara': dict(m_, d='art-tentara', b=10.8, c=134.0, m=134.6, buka=.95, pena=.85)}
