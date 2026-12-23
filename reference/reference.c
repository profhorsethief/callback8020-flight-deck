/* Original Callback 8020 flight-control reference helper.
 * Standalone SDL2 program: no emulator state or global input hooks.
 */
#include <SDL.h>
#include <stdio.h>

enum { REFERENCE_MS = 12000, FOCUS_GRACE_MS = 1000 };

static int render_reference(SDL_Renderer *renderer, SDL_Texture *reference,
                            Uint32 elapsed)
{
    SDL_Rect progress = {16, 618, 0, 8};
    if (elapsed < REFERENCE_MS)
        progress.w = (int)(448U * (REFERENCE_MS-elapsed)/REFERENCE_MS);

    if (SDL_SetRenderDrawColor(renderer,0,0,0,255) != 0 ||
        SDL_RenderClear(renderer) != 0 ||
        SDL_RenderCopy(renderer,reference,NULL,NULL) != 0)
        return -1;
    if (progress.w > 0 &&
        (SDL_SetRenderDrawColor(renderer,108,244,79,255) != 0 ||
         SDL_RenderFillRect(renderer,&progress) != 0))
        return -1;
    SDL_RenderPresent(renderer);
    return 0;
}

int main(int argc, char **argv)
{
    SDL_Window *window = NULL;
    SDL_Renderer *renderer = NULL;
    SDL_Surface *image = NULL;
    SDL_Texture *reference = NULL;
    SDL_Event event;
    Uint32 begin, elapsed, last_render, lost_at = 0;
    int result = 1, done = 0, focused = 0, focus_lost = 0;
    int width = 0, height = 0;

    if (argc != 2) {
        fprintf(stderr,"Usage: %s reference.bmp\n",argv[0]);
        return 1;
    }

    SDL_SetHint(SDL_HINT_RENDER_DRIVER,"software");
    if (SDL_Init(SDL_INIT_VIDEO|SDL_INIT_EVENTS) != 0) {
        fprintf(stderr,"Control reference: SDL init failed: %s\n",SDL_GetError());
        return 1;
    }
    image = SDL_LoadBMP(argv[1]);
    if (!image || image->w != 480 || image->h != 640) {
        fprintf(stderr,"Control reference: invalid 480x640 BMP: %s\n",SDL_GetError());
        goto cleanup;
    }

    window = SDL_CreateWindow("Flight Controls",SDL_WINDOWPOS_CENTERED,
                               SDL_WINDOWPOS_CENTERED,480,640,
                               SDL_WINDOW_SHOWN|SDL_WINDOW_FULLSCREEN_DESKTOP);
    if (!window)
        goto sdl_error;
    renderer = SDL_CreateRenderer(window,-1,SDL_RENDERER_SOFTWARE);
    if (!renderer)
        goto sdl_error;
    if (SDL_RenderSetLogicalSize(renderer,480,640) != 0)
        goto sdl_error;

    reference = SDL_CreateTextureFromSurface(renderer,image);
    if (!reference)
        goto sdl_error;
    SDL_FreeSurface(image);
    image = NULL;
    SDL_ShowCursor(SDL_DISABLE);

    if (render_reference(renderer,reference,0) != 0)
        goto sdl_error;
    if (SDL_GetRendererOutputSize(renderer,&width,&height) != 0)
        goto sdl_error;
    printf("Control reference: first frame visible, renderer %dx%d\n",width,height);
    printf("Control reference: 12-second timer; right softkey (Menu) skips on release\n");
    fflush(stdout);

    begin = SDL_GetTicks();
    last_render = begin;
    focused = (SDL_GetWindowFlags(window)&SDL_WINDOW_INPUT_FOCUS) != 0;
    while (!done) {
        Uint32 now = SDL_GetTicks();
        elapsed = now-begin;
        while (SDL_PollEvent(&event)) {
            if (event.type == SDL_QUIT ||
                (event.type == SDL_WINDOWEVENT &&
                 event.window.event == SDL_WINDOWEVENT_CLOSE)) {
                puts("Control reference: cancelled");
                result = 2;
                done = 1;
                break;
            }
            if (event.type == SDL_WINDOWEVENT) {
                if (event.window.event == SDL_WINDOWEVENT_FOCUS_GAINED) {
                    focused = 1;
                    focus_lost = 0;
                } else if (event.window.event == SDL_WINDOWEVENT_FOCUS_LOST &&
                           focused) {
                    lost_at = now;
                    focus_lost = 1;
                }
            }
            /* Dismiss only on release so the continue key cannot be held
             * into the subsequent game process. No F1/F2 handling. */
            if (event.type == SDL_KEYUP &&
                (event.key.keysym.sym == SDLK_MENU ||
                 event.key.keysym.sym == SDLK_RETURN ||
                 event.key.keysym.sym == SDLK_SPACE)) {
                puts("Control reference: continued by key release");
                result = 0;
                done = 1;
                break;
            }
        }
        if (done)
            break;
        if (focus_lost && now-lost_at >= FOCUS_GRACE_MS) {
            puts("Control reference: cancelled after switching away");
            result = 2;
            break;
        }
        if (elapsed >= REFERENCE_MS) {
            if (focus_lost) {
                puts("Control reference: cancelled while unfocused");
                result = 2;
            } else {
                puts("Control reference: automatic continuation");
                result = 0;
            }
            break;
        }
        if (now-last_render >= 80U) {
            if (render_reference(renderer,reference,elapsed) != 0)
                goto sdl_error;
            last_render = now;
        }
        SDL_Delay(15);
    }
    goto cleanup;

sdl_error:
    fprintf(stderr,"Control reference: SDL failure: %s\n",SDL_GetError());
    result = 1;
cleanup:
    if (reference)
        SDL_DestroyTexture(reference);
    if (image)
        SDL_FreeSurface(image);
    if (renderer)
        SDL_DestroyRenderer(renderer);
    if (window)
        SDL_DestroyWindow(window);
    SDL_Quit();
    return result;
}
