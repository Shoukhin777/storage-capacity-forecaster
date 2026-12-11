# Created and owned by Shoukhin.
"""Estimate storage growth and remaining time from offline samples."""
import argparse
import json
import math
import statistics

def integer(value, label, maximum, minimum=0):
    if type(value) is not int or not minimum <= value <= maximum:
        raise ValueError("invalid " + label)
    return value

def forecast(capacity_bytes, samples):
    cap = integer(capacity_bytes,"capacity",2**63-1,1)
    if not isinstance(samples,list) or len(samples)<2:
        raise ValueError("at least two samples required")
    points=[]
    previous=-1
    for sample in samples:
        if not isinstance(sample,dict):
            raise ValueError("sample must be an object")
        t=integer(sample.get("at"),"timestamp",10**12)
        y=integer(sample.get("used_bytes"),"used bytes",2**63-1)
        if t<=previous:
            raise ValueError("timestamps must strictly increase")
        points.append((t,y))
        previous=t
    origin=points[0][0]
    offset=points[0][1]
    xs=[t-origin for t,_ in points]
    ys=[y-offset for _,y in points]
    xm,ym=statistics.mean(xs),statistics.mean(ys)
    denominator=math.fsum((x-xm)**2 for x in xs)
    slope=math.fsum((x-xm)*(y-ym) for x,y in zip(xs,ys))/denominator
    latest=points[-1][1]
    available=max(0,cap-latest)
    seconds=0.0 if available==0 else (available/slope if slope>0 else None)
    return {"sample_count":len(points),"capacity_bytes":cap,"latest_used_bytes":latest,
            "available_bytes":available,"growth_bytes_per_day":slope*86400,
            "seconds_until_full":seconds,"already_full":latest>=cap}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:
            x=json.load(f)
        if not isinstance(x,dict):
            raise ValueError("object required")
        print(json.dumps(forecast(x.get("capacity_bytes"),x.get("samples")),indent=2,allow_nan=False))
    except (OSError,ValueError,OverflowError):
        p.error("invalid capacity inventory")
if __name__=="__main__":
    main()
