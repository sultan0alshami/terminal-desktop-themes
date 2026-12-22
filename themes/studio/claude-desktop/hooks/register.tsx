import type { EngineInterface, Register, ThemeSetArgs } from 'claude-code'

import { makeColors } from './make-colors.js'
import { SCENE } from './scene.js'

const SCENE_NAME = 'studio'

// Day is a warm grey wall in sunlight, evening is the same room by lamplight. The accent is the orange of the fan;
// poster red, leaf green, brass and window slate fill the other roles.
const { theme, problems } = makeColors({
  label: 'Studio',
  roles: { accent: '#c4642a', danger: '#b03a30', success: '#5c7f3c', warning: '#b5842a', pro: '#4f6b80' },
  light: {
    gray: {
      anchors: {
        'surface-0': '#dedcd6',
        'surface-1': '#ecebe6',
        'surface-2': '#f8f7f4',
        'text-primary': '#26292c',
        'text-secondary': '#3f4347',
        'text-muted': '#4c5054',
      },
    },
  },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#1d1f22',
        'surface-1': '#24272a',
        'surface-2': '#2a2d31',
        'surface-3': '#2f3337',
        'text-primary': '#eceae5',
        'text-secondary': '#cfccc5',
        'text-muted': '#b3b0a9',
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

    return <Svg source={SCENE} alt="A pixel-art room with a desk by the window: oak shelves with books, a robot, a rocket and a smiling plush cat, a poster of a red sun, a big screen, a laptop, a lamp, an orange fan, a plant and a mesh chair" />
  })
}
