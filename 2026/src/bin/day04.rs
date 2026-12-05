#[allow(unused_imports)]
use aoc2026::file_handler::{advent_downloader, advent_opener};
use regex::Regex;
fn visualiser(input: &str, candidate: &str) {
    let input = input.replace('?', ".");
    let candidate = candidate.repeat(3);
    let re = Regex::new(&input).unwrap();
    if let Some(m) = re.find(&candidate) {
        println!(
            "\x1b[31m{}\x1b[32m{}\x1b[31m{}\x1b[0m",
            &candidate[..m.start()],
            m.as_str(),
            &candidate[m.end()..]
        );
    } else {
        println!("\x1b[31m{}\x1b[0m", candidate);
    }
}

fn main() {
    visualiser("r?o??", "rbo");
    visualiser("o?y??r", "oryo");
    visualiser("??y?v???", "yrv");
    visualiser("?g?y??o", "ogoy");
}
