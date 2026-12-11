# Created and owned by Shoukhin.
"""Calculate explicit encapsulation and TCP packet-size budgets."""
import argparse
import json

def integer(v,name,lo,hi):
    if type(v) is not int or not lo<=v<=hi:
        raise ValueError("invalid "+name)
    return v

def plan(underlay_mtu,overhead_layers,inner_ip_version=4,inner_ip_options_bytes=0,tcp_options_bytes=0):
    mtu=integer(underlay_mtu,"MTU",68,65535)
    if type(inner_ip_version) is not int or inner_ip_version not in (4,6):
        raise ValueError("IP version must be 4 or 6")
    if not isinstance(overhead_layers,list):
        raise ValueError("overhead layers must be an array")
    names=set()
    layers=[]
    for layer in overhead_layers:
        if not isinstance(layer,dict):
            raise ValueError("layer must be an object")
        name=layer.get("name")
        if not isinstance(name,str) or not name.strip() or name in names:
            raise ValueError("layer names must be unique and nonempty")
        names.add(name)
        layers.append({"name":name,"bytes":integer(layer.get("bytes"),"layer overhead",0,65535)})
    ip_extra=integer(inner_ip_options_bytes,"IP options",0,40 if inner_ip_version==4 else 65535)
    tcp_extra=integer(tcp_options_bytes,"TCP options",0,40)
    if tcp_extra%4 or (inner_ip_version==4 and ip_extra%4):
        raise ValueError("IPv4 and TCP option lengths must be multiples of four")
    overhead=sum(x["bytes"] for x in layers)
    inner=mtu-overhead
    fixed_ip=20 if inner_ip_version==4 else 40
    mss=inner-fixed_ip-20
    data=mss-ip_extra-tcp_extra
    if data<0 or inner<0:
        raise ValueError("encapsulation and headers exceed MTU budget")
    minimum=68 if inner_ip_version==4 else 1280
    return {"underlay_mtu":mtu,"encapsulation_bytes":overhead,"inner_mtu":inner,
            "inner_ip_version":inner_ip_version,"base_tcp_mss":mss,
            "tcp_data_budget":data,"below_ip_minimum":inner<minimum,"layers":layers}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:
            x=json.load(f)
        if not isinstance(x,dict):
            raise ValueError("object required")
        print(json.dumps(plan(x.get("underlay_mtu"),x.get("overhead_layers"),x.get("inner_ip_version",4),x.get("inner_ip_options_bytes",0),x.get("tcp_options_bytes",0)),indent=2))
    except (OSError,ValueError):
        p.error("invalid MTU scenario")
if __name__=="__main__":
    main()
