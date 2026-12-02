#[allow(unused_imports)]
use aoc2026::file_handler::{advent_downloader, advent_opener};
use std::collections::HashMap;
fn p1() {
    let input = advent_downloader(1, 2026);
    //let input = advent_opener("day01e.txt");
    let numbers: Vec<i32> = input
        .lines()
        .filter(|x| !x.trim().is_empty())
        .map(|x| x.parse().unwrap())
        .collect();
    let mut counts = HashMap::new();
    for number in numbers {
        *counts.entry(number).or_insert(0) += 1;
    }
    let mut ranked: Vec<(i32, i32)> = counts.into_iter().collect();
    ranked.sort_by_key(|x| std::cmp::Reverse(x.1));
    let top_three: Vec<i32> = ranked.into_iter().take(3).map(|x| x.0).collect();
    println!("[p1]: {:?}", top_three);
    let result: i32 = top_three.into_iter().product();
    println!("[p1]: {}", result);
}

fn p2() {
    let input = advent_downloader(1, 2026);
    //let input = advent_opener("day01e.txt");
    let numbers: Vec<i32> = input
        .lines()
        .filter(|x| !x.trim().is_empty())
        .map(|x| x.parse().unwrap())
        .collect();
    let mut counts = HashMap::new();
    for number in numbers {
        *counts.entry(number).or_insert(0) += 1;
    }
    let mut ranked: Vec<(i32, i32)> = counts.into_iter().collect();
    ranked.sort_by_key(|x| x.1);
    let bottom_three: Vec<i32> = ranked.into_iter().take(3).map(|x| x.0).collect();
    println!("[p2]: {:?}", bottom_three);
    let result: i32 = bottom_three.into_iter().product();
    println!("[p2]: {}", result);
}

fn main() {
    p1();
    p2();
}
