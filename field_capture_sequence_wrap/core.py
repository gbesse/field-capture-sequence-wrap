
def run(data):
    sequences,modulus=data["sequence"],data["modulus"]
    if not isinstance(sequences,list) or len(sequences)>50000 or type(modulus) is not int or modulus<3 or any(type(x) is not int or not 0<=x<modulus for x in sequences):
        raise ValueError("sequence")
    gaps=[]
    for i,(a,b) in enumerate(zip(sequences,sequences[1:]),1):
        delta=(b-a)%modulus
        if delta!=1:
            gaps.append(dict(position=i,delta=delta,duplicate=delta==0))
    return {"non_unit_steps":gaps}
