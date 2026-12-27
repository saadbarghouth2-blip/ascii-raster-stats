# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Open Tool contributors
import math

def statistics(text):
    lines=[line.strip() for line in text.splitlines() if line.strip()];header={};index=0
    allowed={'ncols','nrows','xllcorner','yllcorner','xllcenter','yllcenter','cellsize','nodata_value'}
    while index<len(lines):
        parts=lines[index].split()
        if len(parts)!=2 or parts[0].lower() not in allowed:break
        key=parts[0].lower()
        if key in header:raise ValueError('Duplicate ASCII grid header key.')
        header[key]=float(parts[1]);index+=1
    if not {'ncols','nrows','cellsize'}<=header.keys() or not ({'xllcorner','xllcenter'}&header.keys()) or not ({'yllcorner','yllcenter'}&header.keys()):raise ValueError('ASCII grid header is incomplete.')
    columns=int(header['ncols']);rows=int(header['nrows'])
    if columns<1 or rows<1 or columns!=header['ncols'] or rows!=header['nrows'] or header['cellsize']<=0 or len(lines)-index!=rows:raise ValueError('Invalid grid dimensions or row count.')
    nodata=header.get('nodata_value',-9999);count=missing=0;mean=m2=total=0.0;minimum=maximum=None
    for line in lines[index:]:
        values=line.split()
        if len(values)!=columns:raise ValueError('Raster row does not match ncols.')
        for token in values:
            value=float(token)
            if value==nodata:missing+=1;continue
            if not math.isfinite(value):raise ValueError('Raster contains a nonfinite non-nodata value.')
            count+=1;total+=value;delta=value-mean;mean+=delta/count;m2+=delta*(value-mean)
            minimum=value if minimum is None else min(minimum,value);maximum=value if maximum is None else max(maximum,value)
    return {'header':header,'count':count,'nodata_count':missing,'min':minimum,'max':maximum,'sum':total,'mean':mean if count else None,'stddev_population':math.sqrt(max(0,m2/count)) if count else None}
