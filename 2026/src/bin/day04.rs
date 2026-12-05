#[allow(unused_imports)]
use aoc2026::file_handler::{advent_downloader, advent_opener};
//use regex::Regex;
//fn visualiser(input: &str, candidate: &str) {
//let input = input.replace('?', ".");
//let candidate = candidate.repeat(3);
//let re = Regex::new(&input).unwrap();
//if let Some(m) = re.find(&candidate) {
//println!(
//"\x1b[31m{}\x1b[32m{}\x1b[31m{}\x1b[0m",
//&candidate[..m.start()],
//m.as_str(),
//&candidate[m.end()..]
//);
//} else {
//println!("\x1b[31m{}\x1b[0m", candidate);
//}
//}

fn p1() {
    //let input = "o?y??r";
    let lines = advent_downloader(4, 2026);
    let lines = lines.lines().map(str::trim);
    let mut count = 0;
    for l in lines {
        let bytes = l.as_bytes();
        for i in 1..=bytes.len() {
            let mut candidate = Vec::new();
            candidate.resize(i, b'?');

            let valid = bytes.iter().enumerate().all(|(idx, &c)| {
                if c == b'?' {
                    return true;
                }

                let pos = idx % i;

                if candidate[pos] == b'?' {
                    candidate[pos] = c
                }

                candidate[pos] == c
            });

            if valid {
                //println!(
                //"len={}, candidate={}",
                //i,
                //String::from_utf8_lossy(&candidate)
                //);
                count += i;
                break;
            }
        }
    }
    println!("[p1]: count={}", count);
}

fn p2() {
    //let input = "o?y??r";
    let input = advent_downloader(4, 2026);
    let input: String = input.lines().map(str::trim).collect();
    let mut count = 0;
    let bytes = input.as_bytes();
    for i in 1..=bytes.len() {
        let mut candidate = Vec::new();
        candidate.resize(i, b'?');

        let valid = bytes.iter().enumerate().all(|(idx, &c)| {
            if c == b'?' {
                return true;
            }

            let pos = idx % i;

            if candidate[pos] == b'?' {
                candidate[pos] = c
            }

            candidate[pos] == c
        });

        if valid {
            //println!(
            //"len={}, candidate={}",
            //i,
            //String::from_utf8_lossy(&candidate)
            //);
            count += i;
            break;
        }
    }
    println!("[p2]: count={}", count);
}

fn main() {
    //visualiser("r?o??", "rbo");
    //visualiser("o?y??r", "oryo");
    //visualiser("??y?v???", "yrv");
    //visualiser("?g?y??o", "ogoy");
    p1();
    p2();
}
