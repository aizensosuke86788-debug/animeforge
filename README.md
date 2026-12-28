# Sakugami AnimeGen

A free, open-source anime fight video generator that fuses four stages into one pipeline:

1. **Wan 2.2 Image2Video A14B** generates each 5-second shot from a starting frame.
2. **SeedVR2 or FlashVSR** restores detail and upscales the approved shot.
3. **RealCUGAN / RealESRGAN anime** cleans cel-shaded line art when diffusion upscaling changes faces.
4. **RIFE** interpolates motion from 16 fps to 32 fps.

The models are not merged into one weight file. They are fused into one generator pipeline, which is how these tools are designed to work together. No credits, no payment method. The only limit is free GPU time on Kaggle or Colab.

## Quick test without GPU

Enhance an existing clip locally with the built-in FFmpeg fallback chain:

```bash
cd ~/workspace/anime-video-generator
python3 -m src.animegen.cli enhance \
  --input ~/workspace/hashirama-vs-naruto/partie-1-test.mp4 \
  --output outputs/partie-1-enhanced.mp4 \
  --width 960 --fps 32
```

The fallback uses Lanczos upscale, light sharpening and motion interpolation. It proves the pipeline end to end. The GPU stages replace the fallback filters with SeedVR2/FlashVSR, RealCUGAN and RIFE for final quality.

## Shot plan

```bash
python3 -m src.animegen.cli plan --title "Hashirama vs Naruto" --shots 8
```

## Kaggle quality settings

- Wan 2.2 I2V A14B quantized FP8 or GGUF through WanGP or ComfyUI
- Transformer Compilation disabled on Tesla T4 (verified fix for the CUDA Graphs capture error)
- Draft: 480x832, 81 frames, Lightning 4 steps
- Final: 576x1024 when coherent, slower higher-step setting
- One clear action per shot, strong starting frame, contact-sheet check before upscale
- Stop the GPU session after each batch to protect the free quota
