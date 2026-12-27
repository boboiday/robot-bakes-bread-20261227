# robot-bakes-bread-20261227

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/boboiday/robot-bakes-bread-20261227/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/boboiday/robot-bakes-bread-20261227/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)

A tiny, earnest kitchen robot dusted head to toe in flour beams with pride as it holds up its very first sourdough loaf, which is hilariously lopsided.

## Run it

```sh
python3 main.py
```

This writes `/output/entry.png`, byte-identical to the shipped `entry.png`, on every run.

You only need Python 3.13 or later, with no third-party packages. `/output` is created if it doesn't exist. Each run replaces the file in a single step, so running it again is always safe. If the source is missing, isn't a PNG, is too small, or the copy doesn't match it byte for byte, the script exits with an error instead of writing a bad image.
