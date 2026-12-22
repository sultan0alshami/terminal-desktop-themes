import { expect, test } from 'claude-code/testing'

const BACKDROP = {
  plugin: 'saut-najdi',
  component: 'Backdrop',
  requestId: 'backdrop',
  props: { scene: 'saut-najdi', plugin: 'saut-najdi', glass: { blur: 0, opacity: 0.3 } },
} as const

test('session start sets the colours and the scene', async ($, on) => {
  const sets: unknown[] = []

  on('theme.set', (_, e) => {
    sets.push(e)

    return { value: { isDrawn: true, requestId: 'theme' } }
  })
  on('session.start', (_, e) => ({ cwd: e.cwd }))

  await $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })

  const look = sets[0] as { colors?: { label: string }; backdrop?: { scene?: string } }

  expect(look.colors?.label).toBe('Saut Najdi')
  expect(look.backdrop?.scene).toBe('saut-najdi')
})

test('the backdrop draws its scene on desktop and mobile', async $ => {
  for (const surface of ['desktop', 'mobile'] as const) {
    const ui = await $.ui.mount({ ...BACKDROP, surface })

    expect((await ui.find({ type: 'Svg' })) !== undefined).toBe(true)
    await ui.unmount()
  }
})
