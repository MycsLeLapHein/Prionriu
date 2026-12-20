import sys; sys.path.insert(0,'tools'); from pack import *
out='/home/user/prionriu/assets/vie'; U='/mnt/user-data/uploads/'
for f,name,H in [('936a47eb-Generated_Image_December_20__2026_-_10_22PM.jpg','renard',110),('4ca0e7e5-Generated_Image_December_20__2026_-_10_22PM.jpg','oiseau',110),('f507f176-Generated_Image_December_20__2026_-_10_24PM.jpg','papillon',90)]:
    arr=key_flood(Image.open(U+f),True); fr=comps(arr,1,4,minfrac=.3); print(name,len(fr))
    pack(fr[:4],H).save(f'{out}/{name}.png')
