#[allow(unused_imports)]
use aoc2026::file_handler::{advent_downloader, advent_opener};
fn p1() {
    let input = advent_downloader(3, 2026);
    //let input = advent_opener("day03e.txt");
    let grid: Vec<Vec<char>> = input.lines().map(|l| l.chars().collect()).collect();
    //println!("{:?}", grid);
    let mut count: i32 = 0;
    for y in 0..grid.len() {
        for x in 0..grid[y].len() {
            let v = grid[y][x];
            if v != '#' {
                continue;
            }
            let grid_bound = (grid.len() - y).min(grid[y].len() - x);
            let offsets: [(usize, usize); 3] = [(1, 0), (0, 1), (1, 1)];
            for z in 1..grid_bound {
                let is_square = offsets
                    .map(|(dx, dy)| {
                        let nx = x + dx * z;
                        let ny = y + dy * z;
                        let nv = grid[ny][nx];
                        nv == '#'
                    })
                    .into_iter()
                    .all(|v| v);
                count += is_square as i32;
            }
        }
    }
    println!("[p1]: count={}", count);
}
fn p2() {
    let input = advent_downloader(3, 2026);
    //let input = advent_opener("day03e.txt");
    let grid: Vec<Vec<char>> = input.lines().map(|l| l.chars().collect()).collect();
    //println!("{:?}", grid);
    let mut count: i32 = 0;
    for y in 0..grid.len() {
        for x in 0..grid[y].len() {
            let v = grid[y][x];
            if v != '#' {
                continue;
            }
            let grid_bound = grid.len().max(grid[0].len()) as i32;
            for dx in 1..grid_bound {
                for dy in 0..grid_bound {
                    let offsets = [(dx, dy), (-dy, dx), (dx - dy, dy + dx)];
                    let is_square = offsets.into_iter().all(|(ox, oy)| {
                        let nx = x as i32 + ox;
                        let ny = y as i32 + oy;
                        if ny < 0 || ny >= grid.len() as i32 {
                            return false;
                        }

                        if nx < 0 || nx >= grid[ny as usize].len() as i32 {
                            return false;
                        }

                        grid[ny as usize][nx as usize] == '#'
                    });
                    count += is_square as i32;
                }
            }
        }
    }
    println!("[p2]: count={}", count);
}

fn main() {
    p1();
    p2();
}
