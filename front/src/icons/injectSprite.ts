import sprite from './sprite.svg?raw'

const ROOT_ID = 'mf-icon-sprite-root'

export function injectSvgSprite(): void {
  if (typeof document === 'undefined') return
  if (document.getElementById(ROOT_ID)) return
  const wrap = document.createElement('div')
  wrap.id = ROOT_ID
  wrap.setAttribute('aria-hidden', 'true')
  wrap.innerHTML = sprite.trim()
  document.body.insertBefore(wrap, document.body.firstChild)
}
