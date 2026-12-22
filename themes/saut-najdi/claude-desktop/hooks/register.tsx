import type { EngineInterface, Register, ThemeSetArgs } from 'claude-code'

import { makeColors } from './make-colors.js'
import { SCENE } from './scene.js'

const SCENE_NAME = 'saut-najdi'

// Najd at night: a deep blue page, near-white text, cyan as the accent, with a mint green,
// an amber and a soft red for the states and violet for the rest.
const { theme, problems } = makeColors({
  label: 'Saut Najdi',
  only: 'dark',
  roles: { accent: '#5fd8f2', danger: '#ff6b7f', success: '#5ee0b0', warning: '#f5c26b', pro: '#b98ce0' },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#080d1c',
        'surface-1': '#0c1326',
        'surface-2': '#0f1730',
        'surface-3': '#131c38',
        'text-primary': '#eef1f8',
        'text-secondary': '#c9d0e0',
        'text-muted': '#aeb8cd',
      },
    },
  },
})

// The scene is already quiet where the words sit, so the panels over it need only a thin veil. No blur: blurring a
// moving backdrop costs CPU on every change underneath. On Windows the backdrop shows only with
// Settings > Personalization > Colors > Transparency effects on.
const LOOK: ThemeSetArgs = {
  colors: theme,
  backdrop: { scene: SCENE_NAME, glass: { blur: 0, tint: '#080d1c', opacity: 0.3 } },
}

// The theme stands for the session; re-send it when a client attaches so one that joined late gets it.
async function applyLook($: EngineInterface): Promise<void> {
  const set = await $.theme.set(LOOK)

  $.ui.status(set.isDrawn ? undefined : set.reason)
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    const unpainted = problems.find(line => line.startsWith("Desktop won't paint"))

    if (unpainted !== undefined) {
      $.ui.toast(unpainted)
    }
    await applyLook($)

    return next(e)
  })

  on('session.attach', async ($, e, next) => {
    const result = await next(e)

    await applyLook($)

    return result
  })

  // Drawn once, as a plain picture; the scene's own CSS moves it. Never redraw it on a timer.
  on('ui.render', { component: 'Backdrop' }, ($, e, next) => {
    if (e.props.plugin !== $.plugin.name || e.props.scene !== SCENE_NAME) {
      return next(e)
    }
    if (e.surface !== 'desktop' && e.surface !== 'mobile') {
      return next(e)
    }

    const { Svg } = $.ui.resolve(e)

    return <Svg source={SCENE} alt="A pixel-art desert camp at night: a black goat-hair tent with a Sadu band, a camel, a fire with a coffee pot, palms, the cliffs of Tuwaiq, a sound wave on the horizon, a full moon and stars" />
  })
}
