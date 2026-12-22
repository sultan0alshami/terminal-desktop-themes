import type { EngineInterface, Register, ThemeSetArgs } from 'claude-code'

import { makeColors } from './make-colors.js'
import { SCENE } from './scene.js'

const SCENE_NAME = 'majlis'

// Night is the goat-hair dark around the hearth, day is wool in morning light. Saffron is the accent so madder red
// can keep its meaning as danger; sidr green, gold and indigo fill the other roles.
const { theme, problems } = makeColors({
  label: 'Majlis',
  roles: { accent: '#cf7a1b', danger: '#a3231b', success: '#5f7f2a', warning: '#b8901a', pro: '#3f5687' },
  light: {
    gray: {
      anchors: {
        'surface-0': '#e3d4ba',
        'surface-1': '#f0e6d4',
        'surface-2': '#fbf7f0',
        'text-primary': '#2b221c',
        'text-secondary': '#43372c',
        'text-muted': '#52443a',
      },
    },
  },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#16110d',
        'surface-1': '#1f1813',
        'surface-2': '#261d17',
        'surface-3': '#2c231b',
        'text-primary': '#f1e7d6',
        'text-secondary': '#d3c5ad',
        'text-muted': '#b9a98f',
      },
    },
  },
})

// The scene is already quiet where the words sit, so the panels over it need only a thin veil. No blur: blurring a
// moving backdrop costs CPU on every change underneath. On Windows the backdrop shows only with
// Settings > Personalization > Colors > Transparency effects on.
const LOOK: ThemeSetArgs = {
  colors: theme,
  backdrop: { scene: SCENE_NAME, glass: { blur: 0, opacity: 0.3 } },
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

    return <Svg source={SCENE} alt="A Najdi sitting room: a hearth fire under shelves of coffee pots, Sadu cushions and rug, an incense burner, and a man in thawb and shimagh working on his laptop" />
  })
}
