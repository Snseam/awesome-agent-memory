"""Run from repository root; no installation, network or provider required."""
import argparse
from dataclasses import asdict, is_dataclass
import json
from pathlib import Path
import sys
from . import __version__
from .core import digest, Event
from .demos import run_lesson
from .experiments import fixture, grade, predict, score_predictions

ROOT = Path(__file__).parent
LIMITS = [
    'synthetic_mechanism: not LLM effectiveness or official benchmark reproduction',
    'No provider calls, model runs, semantic embeddings or real-user outcomes',
    'Word counts are proxies, not model tokens',
    'Literal first-match reader; full history sorts by ingestion and fails on overflow',
    'Source revocation is logical filtering, not physical or parameter erasure',
    'Derived supports track revocation; supersession needs explicit summary rebuild',
    'Small public correlated fixtures cannot establish generalization or significance',
    'Graph one-hop negative control deliberately omits requested relations; not a fair system comparison',
]


def encode(obj):
    if is_dataclass(obj):
        return asdict(obj)
    raise TypeError(type(obj).__name__)


def write(path, value):
    with path.open('x', encoding='utf-8') as handle:
        json.dump(value, handle, ensure_ascii=False, sort_keys=True, indent=2, default=encode)
        handle.write('\n')


def prepare_output(raw):
    path = Path(raw).expanduser()
    if path.is_symlink() or (path.exists() and (not path.is_dir() or any(path.iterdir()))):
        raise ValueError('output must be a new or empty non-symlink directory')
    # macOS /tmp itself is a standard symlink. Resolve ancestors while retaining
    # the explicit leaf-symlink rejection and exclusive file creation.
    path = path.resolve()
    path.mkdir(parents=True, exist_ok=True)
    return path


def envelope(config, inputs, results, lesson=None):
    code = {str(p.relative_to(ROOT)): p.read_text(encoding='utf-8') for p in sorted(ROOT.rglob('*.py'))}
    fixtures = {p.name: fixture(p.stem) for p in sorted((ROOT/'fixtures').glob('*.json'))}
    return {'schema_version':1,'mode':'synthetic_mechanism','version':__version__,
            'lesson':lesson,'config':config,'inputs':inputs,'results':results,
            'fixture_hash':digest(fixtures),'code_hash':digest(code),
            'content_hash':digest({'inputs':inputs,'results':json.loads(json.dumps(results,default=encode))}),
            'limits':LIMITS}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    run = commands.add_parser('run')
    run.add_argument('lesson', choices=['all']+[f'{n:02}' for n in range(1,15)])
    grading = commands.add_parser('grade')
    grading.add_argument('--implementation', choices=['reference','starter'],default='starter')
    for name in ('predict','score'):
        cmd = commands.add_parser(name)
        cmd.add_argument('--fixture', choices=['development','challenge_variant'], default='development')
        if name == 'predict':
            cmd.add_argument('--strategy', choices=['no_memory','recent','full_history','simple_retrieval','temporal'],default='temporal')
            cmd.add_argument('--budget', type=int, default=18)
        else:
            cmd.add_argument('--predictions', required=True, help='JSON list of prediction/status records, or manual string/null answers')
    for cmd in (run,grading,commands.choices['predict'],commands.choices['score']):
        cmd.add_argument('--output',required=True)
    args = parser.parse_args(argv)
    try:
        if getattr(args,'budget',0) < 0:
            raise ValueError('budget must be nonnegative')
        output = prepare_output(args.output)
        files = []
        config = {k:v for k,v in vars(args).items() if k != 'output'}
        if args.command == 'run':
            numbers = range(1,15) if args.lesson=='all' else [int(args.lesson)]
            for number in numbers:
                inputs, results = run_lesson(number,output)
                name = f'lesson-{number:02}.json'
                write(output/name,envelope(config,inputs,results,number))
                files.append(name)
        elif args.command == 'grade':
            write(output/'grading.json',envelope(config,{},grade(args.implementation)))
            files.append('grading.json')
        elif args.command == 'predict':
            data = fixture(args.fixture)
            events = [Event(**e) for e in data['events']]
            queries = [{k:v for k,v in q.items() if k != 'gold'} for q in data['queries']]
            result = {'strategy':args.strategy,'budget_words':args.budget,
                      'rows':[{'query':q,**predict(events,q,args.strategy,args.budget)} for q in queries]}
            predictions = [{'prediction':r['prediction'],'status':r['status']} for r in result['rows']]
            write(output/'predictions.json',predictions)
            write(output/'prediction-record.json',envelope(config,{},result))
            files += ['predictions.json','prediction-record.json']
        else:
            predictions = json.loads(Path(args.predictions).read_text(encoding='utf-8'))
            result = score_predictions(fixture(args.fixture),predictions)
            write(output/'score.json',envelope(config,{'predictions':predictions},result))
            files.append('score.json')
        write(output/'manifest.json',{'mode':'synthetic_mechanism','version':__version__,
                                    'files':{p.name:digest(p.read_text(encoding='utf-8')) for p in sorted(output.glob('*.json'))}})
        print(json.dumps({'mode':'synthetic_mechanism','output':str(output),'files':files+['manifest.json']}))
        return 0
    except (ValueError,OSError) as exc:
        parser.exit(2,f'memorylab: {exc}\n')


if __name__ == '__main__':
    sys.exit(main())
