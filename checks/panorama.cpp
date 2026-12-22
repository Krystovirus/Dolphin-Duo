// SPDX-License-Identifier: GPL-2.0-or-later
#include "DuoPanorama.h"
#include <cassert>
#include <cmath>
#include <cstdio>
int main() {
  using namespace DuoPanorama;
  constexpr float standard = 4.f/3, wide = 16.f/9;
  static_assert(Target(standard,1920,1080)==wide);
  static_assert(Target(wide,1920,1080)==wide);
  static_assert(Target(wide,1280,960)==wide);
  static_assert(Target(standard,1280,960)==standard);
  static_assert(Target(standard,0,0)==standard);
  static_assert(HudScale(2,.75f)==1 && HudScale(0,.75f)==1);
  static_assert(EdgeInset(640)==10 && EdgeInset(4)==0);
  float x=standard/Target(standard,1920,1080);
  assert(std::abs(x*1920 - 1440)<0.001);
  assert(std::abs(HudScale(1,x)*1920/1080-standard)<0.00001);
  assert(std::abs(1.f/x - 4.f/3)<0.00001);
  std::puts("PASS: Duo native aspect, Hor+, HUD, 4:3, 16:9, narrow and missing surfaces");
}