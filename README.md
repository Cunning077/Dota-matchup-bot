# Dota Drafting Bot
A drafting bot that uses historic match data to evaluate and pick the best heroes to pick

![Drafting Interface](assets/image1.png)

## Features
- WebBased GUI interface
- Includes all heroes
- Produces best statistical pick

## What It Does
Drafting bot uses 3 different components when deciding best picks: Counter potential,  Team synergy, and Role suitability. Counter synergy is found by getting every known heroes matchup ranking against each opponent player's hero and essentially just picking which of them is the highest. From there Team synergy is a static number that is to be refreshed weekly, which is just 10k matches and logging the winrate of each unique pair of heroes, comparing this to the heros avg winrate to find a advantage. The last section is a publicly supplied static number pulled from 'DotaBuff.com'. These together make a total score which the 3 best are returned and displayed for the user. 

In addition there is a early stage GSI interaction embedded into the process this tracks ingame data and is currently only configured to match hero lanes, This will be later used for an item recommendation algorithm.

## Why This
Ive logged over 585 hours in dota and watch alot of pro matches i never understand how the commentators talk about matchups and stuff so i decided i would investigate how it worked and i originally created this project in crescent, it was a slack bot at the time so now its reconfigured to be a webhosted app.

## How to use
Unfortunatly i am quite broke and have made to many aws accounts so this will run through a exc which will host it all for you

1. Download releases:
Under releases search for Web-Version_V1.1 it is listed under tag

2. Set download as exc:
Depending on your os set the downloaded file as an executable

## Notes
For now ive turned the gsi off as it is in its early stages and isnt ready to be distributed especially since im not sure what the legality of it is. If you would like to use it clone this repo and simply turn on gsi and have it point to the local ip under {Ip}/gsi router. Enjoy the project ;)
