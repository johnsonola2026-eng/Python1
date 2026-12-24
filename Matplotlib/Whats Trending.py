import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
print("="*55)
print("SOCIAL MEDIA TRENDS DASHBOARD")
print("="*55)

days=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
Instagram=[19749,16306,10474,12455,19743,93865,62963]
YouTube=[92652,95612,96523,74629,26956,17358,86302]
Twitter=[29847,24323,92876,37628,12637,18462,94627]
Tiktok=[122683,96386,36583,91883,62549,95727,28123]

platforms={
    "Instagram":(Instagram,'#E1306C'),
    "Youtube":(YouTube,'#FF0000'),
    "Twitter":(Twitter,'#1DA1F2'),
    "Tiktok":(Tiktok,'#000000'),
}

print("WEEKLY POSTS")
print(f"{'Platform':<12}, {'Mon':<6},{'Tue':<6}{'Wed':<6}{'Thu':<6}{'Fri':<6}{'Sat':<6}{'Sun':<6}")
print("-"*72)
total={}
for name, (data,_) in platforms.items():
    total=sum(data)
    totals[name]= total