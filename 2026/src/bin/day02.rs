#[allow(unused_imports)]
use aoc2026::file_handler::{advent_downloader, advent_opener};
use std::collections::HashMap;
fn p1() {
    let lookup = HashMap::from([('r', 0), ('o', 1), ('y', 2), ('g', 3), ('b', 4), ('v', 5)]);
    let input = advent_downloader(2, 2026);
    //let input = advent_opener("day02e.txt");
    let numbers: Vec<i32> = input
        .trim()
        .chars()
        .map(|x| *lookup.get(&x).unwrap())
        .collect();
    //println!("{:?}", numbers);

    let mut ptr = 0;
    let mut count = 0;
    for next in numbers {
        count += (next - ptr - 1).rem_euclid(lookup.len() as i32) + 1;
        //println!("[p1]: count={}, ptr={}, next={}", count, ptr, next);
        ptr = next;
    }
    println!("[p1]: {}", count);
}

fn p2() {
    let lookup = HashMap::from([('r', 0), ('o', 1), ('y', 2), ('g', 3), ('b', 4), ('v', 5)]);
    let sorting_weights =
        HashMap::from([('r', 0), ('o', 5), ('y', 4), ('g', 3), ('b', 2), ('v', 1)]);
    let input = advent_downloader(2, 2026);
    //let input = advent_opener("day02e2.txt");
    let mut chars: Vec<char> = input.trim().chars().collect();
    chars.sort_by_key(|c| sorting_weights.get(c).unwrap());
    let sorted_input: String = chars.into_iter().collect();
    //println!("[p2]: sorted_input={}", sorted_input);
    let numbers: Vec<i32> = sorted_input
        .trim()
        .chars()
        .map(|x| *lookup.get(&x).unwrap())
        .collect();
    //println!("{:?}", numbers);

    let mut ptr = 0;
    let mut count = 0;
    for next in numbers {
        count += (next - ptr - 1).rem_euclid(lookup.len() as i32) + 1;
        //println!("[p2]: count={}, ptr={}, next={}", count, ptr, next);
        ptr = next;
    }
    println!("[p2]: {}", count);
}

fn main() {
    p1();
    p2();
}
