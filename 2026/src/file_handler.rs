use reqwest::blocking::Client;
use std::path::Path;
use std::{env, fs};

pub fn advent_opener(filename: &str) -> String {
    fs::read_to_string(Path::new("inputs").join(filename)).unwrap()
}

pub fn advent_downloader(day: u32, year: u32) -> String {
    let filename = format!("day{day:02}.txt");
    let path = Path::new("inputs").join(&filename);

    if path.is_file() {
        return advent_opener(&filename);
    }

    let cookie = env::var("AOC_SESSION").expect("AOC_SESSION not set");
    let url = format!("https://adventofcode.com/{year}/day/{day}/input");

    let input = Client::new()
        .get(url)
        .header("Cookie", format!("session={cookie}"))
        .header("User-Agent", "Personal Advent of Code input downloader")
        .send()
        .unwrap()
        .error_for_status()
        .unwrap()
        .text()
        .unwrap();

    fs::create_dir_all("inputs").unwrap();
    fs::write(path, &input).unwrap();

    input
}
