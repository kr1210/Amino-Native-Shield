import json,os,base64,urllib.request,sys,concurrent.futures as cf
key=None
for l in open(os.path.expanduser('~/.hermes/.env')):
    l=l.strip()
    if l.startswith('OPENAI_API_KEY=') or l.startswith('export OPENAI_API_KEY='):
        key=l.split('=',1)[1].strip().strip('"').strip("'")
assert key
STYLE=(" Shot on 35mm film, candid documentary photograph, natural light, slight grain, muted realistic colours,"
       " imperfect real-world setting, no text, no logos, no watermarks, not glossy, not studio-perfect.")
P={
 'hero':"Close-up of an adult woman's chalked hands gripping wooden gymnastics rings in a worn community gym, chalk dust in the air, background softly out of focus.",
 'rings':"A man in his thirties doing a ring support hold on wooden gymnastics rings hung from a beam in a garage gym, concrete floor, morning light from an open roller door.",
 'handstand':"A woman practising a handstand against a white-painted brick wall in a small apartment living room, rug pushed aside, houseplants, afternoon light.",
 'barbell':"A loaded barbell resting on the floor of a modest gym, worn rubber mats, a chalk bowl and a paper training log with pencil beside it, overhead fluorescent light.",
 'kitchen':"Home kitchen counter with meal prep in glass containers: rice, roast chicken, greens, sweet potato, a chopping board and knife, daylight from a window, slightly messy.",
 'mobility':"A person in a deep squat stretch on a yoga mat in a sunlit bedroom, early morning, coffee mug on the floor nearby, relaxed and real.",
 'bodyweight':"A group of three adults doing push-ups on grass in a city park in the early morning, backpacks and water bottles nearby, overcast light.",
 'course':"A coach in a hoodie explaining a squat to a client in a small independent gym, whiteboard with handwritten sets in the background out of focus.",
}
def gen(name):
    out=f'raw/{name}.png'
    if os.path.exists(out): return name,'cached'
    body=json.dumps({"model":"gpt-image-2","prompt":P[name]+STYLE,"size":"1536x1024","quality":"medium","n":1}).encode()
    req=urllib.request.Request('https://api.openai.com/v1/images/generations',data=body,headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'})
    try:
        r=json.loads(urllib.request.urlopen(req,timeout=300).read())
        open(out,'wb').write(base64.b64decode(r['data'][0]['b64_json'])); return name,'ok'
    except urllib.error.HTTPError as e: return name,'ERR '+e.read().decode()[:300]
    except Exception as e: return name,'ERR '+str(e)[:200]
with cf.ThreadPoolExecutor(4) as ex:
    for n,s in ex.map(gen,P): print(n,s,flush=True)
