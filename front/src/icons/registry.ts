/** 与 `sprite.svg` 中各 symbol 的 id 一致，供 svg use 引用 */
export const IconId = {
  Arrow: 'icon-arrow',
  Circle: 'icon-circle',
  Select: 'icon-select',
  Drag: 'icon-drag',
  Ellipse: 'icon-ellipse',
  Line: 'icon-line',
  Rect: 'icon-rect',
  Rhombic: 'icon-rhombic',
  RoundHeadRect: 'icon-round-head-rect',
  RoundRect: 'icon-round-rect',
  Square: 'icon-square',
  Text: 'icon-text',
  Triangle: 'icon-triangle',
  Pen: 'icon-pen',
  Close: 'icon-close',
  Tool: 'icon-tool',
  Pigment: 'icon-pigment',
  Lightning: 'icon-lightning',
} as const

export type SpriteIconId = (typeof IconId)[keyof typeof IconId]

export function spriteIconHref(id: SpriteIconId): string {
  return `#${id}`
}
