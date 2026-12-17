import os
import sys

LINE = "The night you streamed a 4-hour director's cut, I learned patience is a bug; I crash at the credits."

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    
    content = LINE + '\n'
    
    if not (1 <= len(content) <= 140 and content.strip()):
        raise ValueError('validation failed')
    
    primary = out_dir + os.sep + 'entry.txt'
    with open(primary, 'w', encoding='utf-8') as f:
        f.write(content)
    
    if out_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            with open('/output/entry.txt', 'w', encoding='utf-8') as f:
                f.write(content)
        except Exception:
            pass
    
    print(f'{primary} {len(content)}')

if __name__ == '__main__':
    main()
