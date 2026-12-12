import os, json
name, = os.listdir('/input')
data = {}
for line in open('/input/' + name):
    if line.strip():
        record = json.loads(line)
        data.setdefault(record['k'], []).append(record['v'])
open('/output/' + name[:-2] + 'out', 'w').write('\n'.join(f"{key} {len(values)} {sum(values)} {min(values)} {max(values)}" for key, values in sorted(data.items())))